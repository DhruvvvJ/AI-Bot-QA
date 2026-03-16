from ragas.metrics import answer_relevancy
from ragas.llms import LangchainLLMWrapper
from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas import evaluate
from datasets import Dataset
from ragas.run_config import RunConfig
import json
import asyncio
from datetime import datetime

from app.services.llm_service import get_llm
from app.services.embedding_service import get_embeddings


EVAL_QUESTIONS = [
    "What is the main topic of this document?",
    "What are the key points discussed?",
    "What conclusions are drawn in this document?",
    "Who is the target audience for this document?",
    "What problems does this document address?",
]


async def evaluate_rag(session_id: str):
    from app.services.rag_service import query_document

    questions = []
    answers = []
    contexts = []

    print("Running questions through RAG pipeline...")
    for question in EVAL_QUESTIONS:
        print(f"  Q: {question[:60]}...")
        result = await query_document(session_id, question)
        questions.append(question)
        answers.append(result["answer"])
        contexts.append([s["snippet"] for s in result["sources"]])

    dataset = Dataset.from_dict({
        "question": questions,
        "answer": answers,
        "contexts": contexts,
    })

    llm = LangchainLLMWrapper(get_llm(), run_config=RunConfig(max_retries=2))
    embeddings = LangchainEmbeddingsWrapper(get_embeddings())

    print("\nScoring with RAGAS metrics...")
    scores = evaluate(
        dataset=dataset,
        metrics=[answer_relevancy],
        llm=llm,
        embeddings=embeddings,
    )

    return scores


async def run_manual_evaluation(pdf_path: str, session_id: str):
    print(f"\n{'='*50}")
    print(f"Starting manual evaluation")
    print(f"PDF: {pdf_path}")
    print(f"{'='*50}\n")

    scores = await evaluate_rag(session_id)

# Calculate score first
    score = scores['answer_relevancy']
    if isinstance(score, list):
        score = sum(score) / len(score)

    report = {
        "timestamp": datetime.now().isoformat(),
        "pdf_path": pdf_path,
        "questions_tested": len(EVAL_QUESTIONS),
        "scores": {
            "answer_relevancy": score,
        }
    }

    with open("manual_evaluation_report.json", "w") as f:
        json.dump(report, f, indent=2)

    print(f"\n{'='*50}")
    print("EVALUATION RESULTS")
    print(f"{'='*50}")
    print(f"Answer Relevancy: {score:.2f}")

    print(f"\nReport saved to manual_evaluation_report.json")

    return report