"""Step 6b: Connect directly to Groq."""

from langchain_groq import ChatGroq

from hr_assistant import config
from hr_assistant.logger import get_logger

logger = get_logger(__name__)


def get_gateway_llm() -> ChatGroq:
    """Return a Groq chat model."""

    logger.info("Connecting directly to Groq")

    return ChatGroq(
        model=config.LLM_MODEL_NAME,
        api_key=config.GROQ_API_KEY,
        temperature=0
    )