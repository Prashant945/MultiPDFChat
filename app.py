
import streamlit as st
from PyPDF2 import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import (
    GoogleGenerativeAIEmbeddings,
    ChatGoogleGenerativeAI
)
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="MultiPDF Chat",
    page_icon="📚",
    layout="wide"
)

# API key configuration
API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    try:
        API_KEY = st.secrets["GOOGLE_API_KEY"]
    except (KeyError, FileNotFoundError):
        st.error("Please configure GOOGLE_API_KEY.")
        st.stop()

os.environ["GOOGLE_API_KEY"] = API_KEY

# Initialize session state
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

if "messages" not in st.session_state:
    st.session_state.messages = []


@st.cache_resource
def get_embeddings():
    return GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001"
    )


def get_pdf_text(uploaded_files):
    text = ""

    for file in uploaded_files:
        pdf_reader = PdfReader(file)

        for page in pdf_reader.pages:
            text += page.extract_text() or ""

    return text


def get_text_chunks(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=10000,
        chunk_overlap=1000
    )

    return splitter.split_text(text)


def get_vector_store(text_chunks):
    embeddings = get_embeddings()

    vector_store = FAISS.from_texts(
        text_chunks,
        embedding=embeddings
    )

    return vector_store


def chat_with_pdf(question):
    db = st.session_state.vector_store

    if db is None:
        return "Please upload and process your PDFs first."

    docs = db.similarity_search(question, k=4)

    context_text = "\n\n".join(
        [doc.page_content for doc in docs]
    )

    prompt_template = """
    Answer the question using the provided context.

    If the answer is not available in the context,
    say "Answer is not available in the context."

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    model = ChatGoogleGenerativeAI(
        model="gemini-3.1-flash-lite",
        temperature=0.3
    )

    prompt = ChatPromptTemplate.from_template(prompt_template)

    chain = prompt | model | StrOutputParser()

    return chain.invoke({
        "context": context_text,
        "question": question
    })


# Sidebar
with st.sidebar:
    st.header("📄 Upload PDFs")

    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("Process PDFs"):

        if not uploaded_files:
            st.warning("Please upload PDF files.")

        else:
            with st.spinner("Processing PDFs..."):

                raw_text = get_pdf_text(uploaded_files)

                if not raw_text.strip():
                    st.error("No readable text found in PDFs.")

                else:
                    chunks = get_text_chunks(raw_text)

                    st.session_state.vector_store = (
                        get_vector_store(chunks)
                    )

                    st.session_state.messages = []

                    st.success("PDFs processed successfully!")


# Main interface
st.title("📚 MultiPDF Chat")
st.caption("Chat with multiple PDF documents using RAG.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


question = st.chat_input(
    "Ask something about your documents..."
)

if question:

    if st.session_state.vector_store is None:
        st.warning("Please process your PDFs first.")

    else:
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):
            with st.spinner("Analyzing documents..."):

                try:
                    answer = chat_with_pdf(question)

                    st.markdown(answer)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer
                    })

                except Exception as e:
                    st.error(f"Error: {str(e)}")
