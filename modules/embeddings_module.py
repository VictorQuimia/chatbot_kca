# modules/embeddings_module.py
import os
import logging
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.vectorstores import Pinecone as PineconeVectorStore
from pinecone import Pinecone

load_dotenv()

PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")
PINECONE_ENV = os.getenv("PINECONE_ENVIRONMENT")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

pc = Pinecone(api_key=PINECONE_API_KEY)
embeddings = OpenAIEmbeddings(model='text-embedding-3-large', dimensions=3072)
llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0, openai_api_key=OPENAI_API_KEY)

def search_by_embedding_kca(query):
    """Busca información de KCA en Pinecone"""
    try:
        vector_store = PineconeVectorStore.from_existing_index('kca', embeddings)
        retriever = vector_store.as_retriever(search_type='similarity', search_kwargs={'k': 3})
        retrieved_docs = retriever.get_relevant_documents(query)
        processed_query = f"Responde brevemente y profesional:\n{query}\nInfo:\n{retrieved_docs}"
        return llm.invoke(processed_query).content.strip()
    except Exception as e:
        logging.error(f"Error búsqueda KCA: {str(e)}")
        return "⚠️ Error búsqueda en KCA"

def search_by_embedding_ley843(query):
    """Busca información legal Ley 843 en Pinecone"""
    try:
        vector_store = PineconeVectorStore.from_existing_index('ley843', embeddings)
        retriever = vector_store.as_retriever(search_type='similarity', search_kwargs={'k': 3})
        retrieved_docs = retriever.get_relevant_documents(query)
        processed_query = f"Responde con artículos de la Ley 843:\n{query}\nInfo:\n{retrieved_docs}"
        return llm.invoke(processed_query).content.strip()
    except Exception as e:
        logging.error(f"Error búsqueda Ley843: {str(e)}")
        return "⚠️ Error búsqueda en Ley 843"

#Logs de conexión a Pinecone.
#Logs de documentos encontrados.
def search_by_embedding_kca(query):
    logging.info(f"🔍 Buscando en KCA: {query}")
    try:
        vector_store = PineconeVectorStore.from_existing_index('kca', embeddings)
        retriever = vector_store.as_retriever(search_type='similarity', search_kwargs={'k': 3})
        retrieved_docs = retriever.get_relevant_documents(query)
        logging.info(f"✅ {len(retrieved_docs)} documentos relevantes recuperados de KCA")
        ...
