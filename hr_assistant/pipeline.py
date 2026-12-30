"""Wires all components together into one ready-to-use HR assistant."""

from hr_assistant import config
from hr_assistant.agent import create_hr_agent
from hr_assistant.document_loader import load_document
from hr_assistant.llm import get_llm
from hr_assistant.splitter import split_into_chunks
from hr_assistant.tools import create_search_tool
from hr_assistant.guardrails import (
    REFUSAL_MESSAGE,
    check_input,
    check_output,
)

from hr_assistant.vector_store import (
    build_vector_store,
    get_retriever,
    load_vector_store,
    vector_store_exists,
)

from hr_assistant.tracing import check_langsmith_tracing
from hr_assistant.logger import get_logger

logger = get_logger(__name__)


# DATA INGESTION

def build_vector_store_for_document(file_path: str = config.DATA_FILE_PATH):
    """Load, split and embed the document using a local FAISS index."""

    if vector_store_exists():
        print("Found an existing FAISS index. Loading it...")
        logger.info("Existing FAISS index found. Reusing it.")
        return load_vector_store()

    print("No FAISS index found. Building one from scratch...")
    logger.info("Building a new FAISS index.")

    documents = load_document(file_path)
    chunks = split_into_chunks(documents)

    print(f"Loaded '{file_path}' and split it into {len(chunks)} chunks.")

    vector_store = build_vector_store(chunks)

    print("FAISS vector store successfully built and saved locally.")

    return vector_store


# DATA RETRIEVAL AND AGENT CREATION

def build_hr_assistant(file_path: str = config.DATA_FILE_PATH):
    """Build the complete RAG-based HR assistant."""

    logger.info("Building HR assistant...")

    config.check_api_keys()
    check_langsmith_tracing()

    vector_store = build_vector_store_for_document(file_path)

    retriever = get_retriever(vector_store)

    search_tool = create_search_tool(retriever)

    llm = get_llm()

    agent = create_hr_agent(llm, [search_tool])

    logger.info("HR assistant is ready to take questions.")

    return agent


# QUESTION ANSWERING

def ask(agent, question: str) -> str:
    """Ask the HR assistant a question and return its answer."""

    logger.info("User question: %s", question)

    # Input guardrail
    input_is_safe, _ = check_input(question)

    if not input_is_safe:
        return REFUSAL_MESSAGE

    response = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    answer = response["messages"][-1].content

    logger.info("Final answer: %s", answer)

    # Output guardrail
    output_is_safe, _ = check_output(answer)

    if not output_is_safe:
        return REFUSAL_MESSAGE

    return answer