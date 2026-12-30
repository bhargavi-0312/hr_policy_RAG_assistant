"""Step 4: store chunk embeddings locally using FAISS."""

import os

from langchain_community.vectorstores import FAISS

from hr_assistant import config
from hr_assistant.embeddings import get_embeddings_model
from hr_assistant.logger import get_logger

logger = get_logger(__name__)


def build_vector_store(chunks):
    """Embed every chunk and save the vectors locally using FAISS."""

    if not chunks:
        raise ValueError("No document chunks were provided to build the vector store.")

    logger.info("Embedding %d chunk(s) and building FAISS index...", len(chunks))

    embeddings_model = get_embeddings_model()

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings_model,
    )

    vector_store.save_local(config.FAISS_INDEX_PATH)

    logger.info("FAISS index saved at '%s'", config.FAISS_INDEX_PATH)

    return vector_store


def load_vector_store():
    """Load an existing FAISS index from local storage."""

    logger.info("Loading existing FAISS index...")

    embeddings_model = get_embeddings_model()

    return FAISS.load_local(
        config.FAISS_INDEX_PATH,
        embeddings_model,
        allow_dangerous_deserialization=True,
    )


def vector_store_exists() -> bool:
    """Check whether a local FAISS index already exists."""

    index_file = os.path.join(config.FAISS_INDEX_PATH, "index.faiss")
    metadata_file = os.path.join(config.FAISS_INDEX_PATH, "index.pkl")

    return os.path.exists(index_file) and os.path.exists(metadata_file)


def get_retriever(vector_store, k: int = config.TOP_K_RESULTS):
    """Return a retriever that fetches the top-k matching chunks."""

    logger.info("Creating retriever with top_k=%d", k)

    return vector_store.as_retriever(
        search_kwargs={"k": k}
    )