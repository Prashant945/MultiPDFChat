# 📚 MultiPDFChat – Document Interaction Simplified Using RAG

An AI-powered PDF chatbot that allows users to upload multiple PDF documents and interact with their content through natural language queries. Built using Retrieval-Augmented Generation (RAG), LangChain, Google Gemini, and FAISS.

## 🚀 Project Overview

MultiPDFChat simplifies document interaction by enabling users to extract information, retrieve relevant content, and generate context-aware responses from multiple PDF files.

Instead of manually searching through lengthy documents, users can ask questions and receive answers based on the information available in their uploaded PDFs.

## ✨ Key Features

- **Multiple PDF Upload:** Upload and process multiple PDF documents simultaneously.
- **Text Extraction:** Extract textual content from uploaded PDF files using PyPDF2.
- **Text Chunking:** Split extracted text into manageable chunks using RecursiveCharacterTextSplitter.
- **Semantic Search:** Generate vector embeddings using Google Gemini Embeddings.
- **Vector Database:** Store and retrieve document embeddings using FAISS.
- **Context-Aware Responses:** Generate answers using Google Gemini LLM based on retrieved document context.
- **Interactive Chat Interface:** Interact with uploaded documents through a Streamlit-based conversational interface.

## 🏗️ System Architecture

The application follows a Retrieval-Augmented Generation (RAG) pipeline.

1. **PDF Upload:** Users upload multiple PDF documents.
2. **Text Extraction:** Extract text from PDF pages using PyPDF2.
3. **Text Splitting:** Divide extracted text into smaller chunks using RecursiveCharacterTextSplitter.
4. **Embedding Generation:** Convert text chunks into vector embeddings using Google Gemini Embeddings.
5. **Vector Storage:** Store embeddings in the FAISS vector database.
6. **Similarity Search:** Retrieve relevant document chunks based on the user's question.
7. **Response Generation:** Pass retrieved context and user queries to Gemini LLM to generate relevant answers.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| LLM Framework | LangChain |
| Large Language Model | Google Gemini |
| Embedding Model | Gemini Embedding |
| Vector Database | FAISS |
| PDF Processing | PyPDF2 |
| Text Splitting | RecursiveCharacterTextSplitter |
| Environment Management | Python dotenv |

## 📂 Project Structure

```text
MultiPDFChat/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

**Note:** The `.env` file contains sensitive API credentials and should never be uploaded to GitHub.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/MultiPDFChat.git
cd MultiPDFChat
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Google Gemini API Key

Create a `.env` file in the project root directory.

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

### 6. Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 💬 How to Use

1. Launch the MultiPDFChat application.
2. Upload one or more PDF documents.
3. Click the **Process PDFs** button.
4. Wait for text extraction and vector indexing to complete.
5. Enter your questions in the chat interface.
6. Receive AI-generated answers based on the uploaded documents.

## 🌐 Deployment

The application can be deployed using **Streamlit Community Cloud**.

1. Push the project to GitHub.
2. Visit [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect your GitHub repository.
4. Select `app.py` as the entry point.
5. Configure `GOOGLE_API_KEY` under Streamlit Secrets.
6. Deploy the application.

## 🔮 Future Enhancements

- Persistent vector database storage.
- Support for additional document formats such as DOCX and TXT.
- Source citation and page-level references in generated answers.
- User authentication and personalized document management.
- Improved conversational memory for follow-up questions.
- Deployment with scalable backend infrastructure.

## 👨‍💻 Author

**YOUR NAME**

- GitHub: [YOUR_GITHUB_PROFILE](https://github.com/YOUR_USERNAME)
- LinkedIn: [YOUR_LINKEDIN_PROFILE](YOUR_LINKEDIN_URL)

---

⭐ If you find this project useful, consider giving it a star!