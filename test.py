from dotenv import load_dotenv
import os

from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings
)

from langchain_community.vectorstores import FAISS

load_dotenv()

# Embeddings (same as ingestion)
embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

# Load vector DB
db = FAISS.load_local(
    "vector_db",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = db.as_retriever(search_kwargs={"k": 3})

# Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

print("Chatbot is ready! Type your question...\n")

while True:
    query = input("You: ")

    if query.lower() in ["exit", "quit"]:
        break

    docs = retriever.invoke(query)

    context = "\n\n".join([d.page_content for d in docs])

    prompt = f"""
You are a helpful assistant. Use ONLY the context below.

Context:
{context}

Question:
{query}
"""

    response = llm.invoke(prompt)

    print("\nBot:", response.content)
    print("-" * 50)