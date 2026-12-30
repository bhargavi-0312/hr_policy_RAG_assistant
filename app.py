
"""Streamlit chat application for the HR Policy Assistant.

Run with: streamlit run app.py
"""
import os
import streamlit as st

# Load Streamlit secrets into environment variables
for key in [
    "GROQ_API_KEY",
    "JINA_API_KEY",
    "LANGSMITH_TRACING",
    "LANGSMITH_API_KEY",
    "LANGSMITH_ENDPOINT",
    "LANGSMITH_PROJECT",
]:
    if key in st.secrets:
        os.environ[key] = str(st.secrets[key])
import streamlit as st

from hr_assistant.logger import get_logger
from hr_assistant.pipeline import ask, build_hr_assistant

logger = get_logger(__name__)


# PAGE CONFIGURATION

st.set_page_config(
    page_title="HR Policy Assistant",
    page_icon="🤖",
    layout="centered",
)

st.title("🤖 HR Policy Assistant")

st.caption(
    "Your AI-powered assistant for company HR policies. "
    "Ask questions about leave, WFH, probation, notice periods, and more."
)


# INITIALIZE AGENT

@st.cache_resource(show_spinner="Setting up the HR Assistant...")
def get_agent():
    """Build and cache the HR assistant agent."""
    return build_hr_assistant()


try:
    agent = get_agent()

except Exception:
    logger.exception("Failed to initialize HR Assistant")
    st.error(
        "Unable to initialize the HR Assistant. "
        "Please check your API keys, dependencies, and HR policy document."
    )
    st.stop()


# SESSION STATE

if "messages" not in st.session_state:
    st.session_state.messages = []


# SIDEBAR

with st.sidebar:
    st.header("HR Policy Assistant")
    st.write("Ask questions about your company's HR policies.")

    st.divider()

    st.subheader("Supported Topics")
    st.markdown(
        """
        - Leave and holidays
        - Work from home
        - Probation
        - Notice period
        - Reimbursements
        - Code of conduct
        - Exit process
        """
    )

    st.divider()

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# DISPLAY CHAT HISTORY

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# USER INPUT

question = st.chat_input("Ask a question about HR policy...")

if question:

    logger.info("New question received through Streamlit")

    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("Searching HR policies and generating an answer..."):

            try:
                answer = ask(agent, question)

            except Exception:
                logger.exception("Error while generating HR response")

                answer = (
                    "Something went wrong while processing your question. "
                    "Please try again."
                )

        st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    logger.info("HR assistant response completed")