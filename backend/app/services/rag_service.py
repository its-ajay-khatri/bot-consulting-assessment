from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.llms import Ollama
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_classic.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate
from app.db import conversations_col

# ✅ Init once
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

vectordb = Chroma(
    persist_directory="./chroma_db",
    embedding_function=embeddings
)

llm = Ollama(model="llama3.2:3b")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=100
)

prompt_template = """
You are an internal helpful knowledge assistant.

When answering, follow these rules:
- Base your response ONLY on the context below.
- Use precise years, model names, and performance stats when available.
- Do NOT use or infer any external information."

Context:
{context}

Question:
{question}

Answer:
"""

def ingest_document(text, source, conversation_id):

    # print("📄 Indexing for convo: - Injest Document", conversation_id)
    docs = splitter.create_documents(
        [text],
        metadatas=[{
            "source": source,
            "conversation_id": conversation_id
        }]
    )
    vectordb.add_documents(docs)
    vectordb.persist()  # 🔥 IMPORTANT
    

def get_qa_chain(conversation_id, k=4):
    # print("🔍 Querying for convo: - get_qa_chain", conversation_id)
    retriever = vectordb.as_retriever(
        search_kwargs={
            "k": k,
            "filter": {"conversation_id": conversation_id}
        }
    )

    return RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        return_source_documents=True,
        chain_type_kwargs={
            "prompt": PromptTemplate(
                template=prompt_template,
                input_variables=["context", "question"]
            )
        }
    )