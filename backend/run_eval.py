import asyncio
from app.evaluation.manual_eval import run_manual_evaluation
from app.services.rag_service import ingest_document

PDF_PATH = "data/uploads/5d343b72-64a4-4a91-baeb-91ab930022bc.pdf"  # replace with your actual session id
SESSION_ID = "5d343b72-64a4-4a91-baeb-91ab930022bc"  # replace with your actual session id

async def main():
    # First ingest the document into memory
    print("Ingesting document...")
    result = await ingest_document(PDF_PATH, SESSION_ID)
    print(f"Ingested {result['pages']} pages, {result['chunks']} chunks")

    # Then evaluate
    await run_manual_evaluation(PDF_PATH, SESSION_ID)

asyncio.run(main())