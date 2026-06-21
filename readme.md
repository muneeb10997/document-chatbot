# 🤖 AI Document Analyzer Chatbot

An intelligent document analysis chatbot built using **Streamlit**, **Google Gemini**, **FAISS**, and **LangChain**. Upload a PDF document and interact with it through a conversational interface powered by Retrieval-Augmented Generation (RAG).

## 🚀 Features

* 📄 Upload and analyze PDF documents
* ✂️ Automatic document chunking
* 🧠 Vector embeddings using Gemini Embeddings
* 🔍 Semantic search with FAISS Vector Store
* 💬 Interactive chat interface
* ⚡ Real-time response streaming
* 📚 View retrieved chunks used for generating answers
* 🎯 Context-aware question answering
* 🖥️ Clean Streamlit-based UI

---

## 🏗️ Architecture

```text
PDF Document
      │
      ▼
Document Loader
      │
      ▼
Text Splitter
      │
      ▼
Gemini Embeddings
      │
      ▼
FAISS Vector Store
      │
      ▼
Retriever
      │
      ▼
Gemini 2.5 Flash
      │
      ▼
Chat Response
```

---

## 🛠️ Tech Stack

### Frontend

* Streamlit

### LLM & Embeddings

* Google Gemini 2.5 Flash
* Gemini Embedding Model (`gemini-embedding-001`)

### Frameworks

* LangChain

### Vector Database

* FAISS

### Document Processing

* PyPDFLoader
* RecursiveCharacterTextSplitter

---

## 📂 Project Structure

```text
AI-Document-Analyzer/
│
├── app.py
├── .env
├── requirements.txt
├── README.md
│
└── vector_db/
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/AI-Document-Analyzer.git
cd AI-Document-Analyzer
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Linux/Mac:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

Get your Gemini API key from Google AI Studio.

---

## ▶️ Running the Application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## 📋 How It Works

### Step 1: Upload PDF

The user uploads a PDF document through the Streamlit interface.

### Step 2: Document Processing

The document is:

* Loaded using PyPDFLoader
* Split into smaller chunks
* Embedded using Gemini Embeddings
* Stored in a FAISS vector database

### Step 3: Ask Questions

Users can ask natural language questions about the uploaded document.

### Step 4: Retrieval-Augmented Generation (RAG)

The system:

1. Retrieves relevant chunks from FAISS
2. Builds context
3. Sends context + question to Gemini
4. Streams the response back to the UI

---

## 💡 Example Questions

### Resume Analysis

* How many years of experience does this candidate have?
* What are the candidate's strongest skills?
* Generate interview questions for this candidate.
* Is this candidate suitable for a DevOps role?

### Research Documents

* Summarize this document.
* What are the key findings?
* What conclusions were reached?

### Technical Documentation

* Explain the architecture described.
* List all technologies mentioned.
* What deployment strategy is recommended?

---

## 🔍 Retrieval Process

```text
User Question
      │
      ▼
FAISS Retriever
      │
      ▼
Relevant Chunks
      │
      ▼
Prompt Construction
      │
      ▼
Gemini 2.5 Flash
      │
      ▼
Generated Answer
```

---

## 📈 Future Enhancements

* Support for DOCX files
* Support for TXT files
* Conversation memory
* Multi-document analysis
* Source citation highlighting
* Chat export functionality
* User authentication
* Persistent vector storage
* Hybrid search (keyword + semantic)
* Cloud deployment support

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome.

Feel free to fork the repository and submit a pull request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Muneeb Ur Rehman**

DevOps Engineer | Full Stack Developer | AI Engineer

Passionate about building scalable applications, cloud-native systems, automation solutions, and AI-powered products.
