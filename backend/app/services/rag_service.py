from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser


from app.core.config import get_settings
from app.services.llm_service import get_llm
from app.services.embedding_service import get_embeddings

settings = get_settings()

_vector_stores: dict = {}

async def ingest_document(file_path: str, session_id: str) -> dict:
    loader = PyMuPDFLoader(file_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.chunk_size,
        chunk_overlap=settings.chunk_overlap,
        )
    
    chunks = splitter.split_documents(documents)

    embeddings = get_embeddings()

    vectorstore = FAISS.from_documents(chunks, embeddings)
    _vector_stores[session_id] = vectorstore

    return {
        "pages": len(documents),
        "chunks": len(chunks),
        "session_id": session_id,
    }

async def query_document(session_id: str, question: str) -> dict:
    if session_id not in _vector_stores:
        raise ValueError("No document found. Please upload a PDF first.")

    vectorstore = _vector_stores[session_id]

    retriver = vectorstore.as_retriever(
        search_kwargs={"k": settings.max_retrieval_docs}
    )

    prompt = ChatPromptTemplate.from_template("""
    Answer the question based only on the following context:{context}
    Question: {question}""")

    chain = (
        {"context": retriver, "question": RunnablePassthrough()}
        | prompt
        | get_llm()
        | StrOutputParser()
    )

    answer = await chain.ainvoke(question)

    source_docs = retriver.invoke(question)
    sources = [{"page":doc.metadata.get("page","?"), "snippet": doc.page_content[:200],}
    for doc in source_docs]

    return {
        "answer": answer,
        "sources": sources,
        "question": question,
    }
