import os
import tempfile
import streamlit as st 
from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings
)
from datetime import datetime
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()
st.set_page_config(
    page_title="Document Analyzer",
    page_icon="🤖",
    layout="wide"
)

# Session State
if "db" not in st.session_state:
    st.session_state.db = None

if "chunks" not in st.session_state:
    st.session_state.chunks = []

if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:

    st.title("📚 Document Chunks")

    if st.session_state.chunks:

        st.success(
            f"{len(st.session_state.chunks)} Chunks Generated"
        )

        with st.expander("View Chunks"):

            for i, chunk in enumerate(
                st.session_state.chunks[:20]
            ):
                st.markdown(f"### Chunk {i+1}")
                st.write(chunk.page_content[:500])

# Header
st.title("🤖 AI Document Analyzer")

st.markdown("""
Upload a PDF document and ask questions about it.
""")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:

    if st.button("Analyze Document"):

        with st.spinner("Processing Document..."):

            with tempfile.NamedTemporaryFile(
                delete=False,
                suffix=".pdf"
            ) as temp_file:

                temp_file.write(uploaded_file.read())
                pdf_path = temp_file.name

            loader = PyPDFLoader(pdf_path)
            docs = loader.load()

            splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200
            )

            chunks = splitter.split_documents(docs)

            embeddings = GoogleGenerativeAIEmbeddings(
                model="models/gemini-embedding-001"
            )

            db = FAISS.from_documents(
                chunks,
                embeddings
            )

            st.session_state.db = db
            st.session_state.chunks = chunks

            os.remove(pdf_path)

        st.success("Document analyzed successfully!")

if st.session_state.db:

    st.divider()
    st.subheader("💬 Chat")

    for msg in st.session_state.messages:

        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    query = st.chat_input(
        "Ask something about the document..."
    )

    if query:

        st.session_state.messages.append(
            {
                "role": "user",
                "content": query
            }
        )

        with st.chat_message("user"):
            st.markdown(query)

        with st.chat_message("assistant"):

            status = st.empty()

            status.info(
                "🔍 Searching document..."
            )

            retriever = st.session_state.db.as_retriever(
                search_kwargs={"k": 6}
            )

            docs = retriever.invoke(query)

            context = "\n\n".join(
                [doc.page_content for doc in docs]
            )

            today = datetime.now().strftime(
                "%B %d, %Y"
            )

            prompt = f"""
You are an intelligent document analysis assistant.

Today's date is: {today}

Rules:
1. Use only information from the provided context.
2. Never estimate numerical values.
3. Never assume dates, counts, durations, totals, or statistics.
4. If a question requires a calculation:
   - First identify the relevant values from the context.
   - Perform the calculation explicitly.
   - Show the calculation before the final answer.
5. If information is missing, state that it is not available.
6. Distinguish between facts and conclusions.

Context:
{context}

Question:
{query}
"""

            status.info(
                "🤖 Generating answer..."
            )

            llm = ChatGoogleGenerativeAI(
                model="gemini-2.5-flash",
                temperature=0
            )

            def stream_response():

                full_text = ""

                for chunk in llm.stream(prompt):

                    if chunk.content:

                        full_text += chunk.content

                        yield chunk.content

                st.session_state.last_response = full_text

            try:

                answer = st.write_stream(
                    stream_response
                )

            except Exception as e:

                answer = f"Error: {str(e)}"
                st.error(answer)

            status.empty()

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

            with st.expander(
                "📄 Retrieved Chunks Used"
            ):

                for idx, doc in enumerate(docs):

                    st.markdown(
                        f"### Chunk {idx + 1}"
                    )

                    st.write(
                        doc.page_content
                    )