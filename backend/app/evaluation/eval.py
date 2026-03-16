from ragas.testset import TestsetGenerator
from ragas.llms import LangchainLLMWrapper
from ragas.embeddings import LangchainEmbeddingsWrapper
from ragas.run_config import RunConfig

from app.services.llm_service import get_llm
from app.services.embedding_service import get_embeddings

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy
from datasets import Dataset
import asyncio

def get_generator():
    llm = LangchainLLMWrapper(get_llm(), run_config=RunConfig(max_retries=3))
    embeddings = LangchainEmbeddingsWrapper(get_embeddings())

    generator = TestsetGenerator(
        llm=llm,
        embedding_model=embeddings,
    )

    return generator

def generate_testset(pdf_path: str, test_size: int = 5):
    loader = PyMuPDFLoader(pdf_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
    )

    chunks = splitter.split_documents(documents)

    generator = get_generator()
    testset = generator.generate_with_langchain_docs(
        documents=chunks,
        testset_size=test_size,
    )

    return testset

async def evaluate_rag(session_id: str, testset):
    from app.services.rag_service import query_document

    questions = []
    answers = []
    contexts = []
    ground_truths = []

    for item in testset.to_pandas().itertuples():
        question = item.user_input
        ground_truth = item.reference

        result = await query_document(session_id, question)

        questions.append(questions)
        answers.append(result["answer"])
        contexts.append([s["snippet"] for s in result["sources"]])
        ground_truths.append(ground_truth)

    dataset = Dataset.from_dict({
        "question": questions,
        "answer": answers,
        "context": contexts,
        "ground_truth": ground_truths,
    })

    scores =  evaluate(
        dataset=dataset,
        metrics=[faithfulness, answer_relevancy],
    )

    return scores

import json
from datetime import datetime


async def run_evaluation(pdf_path: str, session_id: str, test_size: int = 5):
    print(f"\n{'='*50}")
    print(f"Starting evaluation for: {pdf_path}")
    print(f"{'='*50}\n")

    # Step 1: Generate testset
    print("Generating testset...")
    testset = generate_testset(pdf_path, test_size)
    print(f"Generated {test_size} test questions\n")

    # Step 2: Evaluate
    print("Running evaluation...")
    scores = await evaluate_rag(session_id, testset)

    # Step 3: Save report
    report = {
        "timestamp": datetime.now().isoformat(),
        "pdf_path": pdf_path,
        "test_size": test_size,
        "scores": {
            "faithfulness": scores["faithfulness"],
            "answer_relevancy": scores["answer_relevancy"],
        }
    }

    with open("evaluation_report.json", "w") as f:
        json.dump(report, f, indent=2)

    print(f"\n{'='*50}")
    print("EVALUATION RESULTS")
    print(f"{'='*50}")
    print(f"Faithfulness:     {scores['faithfulness']:.2f}")
    print(f"Answer Relevancy: {scores['answer_relevancy']:.2f}")
    print(f"\nReport saved to evaluation_report.json")

    return report

