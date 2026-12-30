from hr_assistant.gateway import get_gateway_llm
from hr_assistant.logger import get_logger

logger = get_logger(__name__)


def get_llm():
    logger.info("Initializing LLM via Groq")
    return get_gateway_llm()