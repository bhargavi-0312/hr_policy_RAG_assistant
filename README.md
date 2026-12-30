# HR Policy RAG Assistant

An AI-powered HR Policy Assistant built using **Retrieval-Augmented Generation (RAG)** that enables users to interact with company HR policies through natural language. The application retrieves relevant information from HR policy documents and generates contextual answers using Large Language Models.

**Live Demo:** https://hrpolicyragassistant.streamlit.app/

---

## Overview

The HR Policy RAG Assistant simplifies access to organizational HR policies by allowing employees to ask questions in natural language instead of manually searching through lengthy policy documents.

The application uses a Retrieval-Augmented Generation architecture combining document processing, semantic search, vector embeddings, and LLM-powered response generation.

It also incorporates input and output guardrails to detect prompt injection attempts, unauthorized requests, sensitive information disclosure, and unsafe responses.

## Key Features

- **Retrieval-Augmented Generation:** Generates answers grounded in the provided HR policy documents.
- **Semantic Search:** Uses Jina embeddings to understand the meaning of user queries.
- **FAISS Vector Database:** Stores and retrieves document embeddings efficiently using a local vector index.
- **Groq LLM Integration:** Uses Groq-hosted language models for fast response generation.
- **AI Safety Guardrails:** Validates user inputs and generated responses using a dedicated safety model.
- **LangSmith Integration:** Supports optional tracing and monitoring of LLM interactions.
- **Interactive Chat Interface:** Provides a conversational interface built with Streamlit.
- **Persistent Vector Index:** Reuses an existing FAISS index to avoid unnecessary document reprocessing.

## System Architecture

```text
             User
              |
              v
       Streamlit Interface
              |
              v
       Input Guardrails
              |
              v
         RAG Agent
              |
              v
       Search HR Policy Tool
              |
              v
          Retriever
              |
              v
         FAISS Index
              |
              v
       Jina Embeddings
              |
              v
      Relevant Document Chunks
              |
              v
         Groq LLM
              |
              v
       Output Guardrails
              |
              v
       Final Response
```

### Document Ingestion Pipeline

```text
HR Policy Document
        |
        v
  Document Loader
        |
        v
   Text Splitter
        |
        v
  Jina Embeddings
        |
        v
   FAISS Vector Store
        |
        v
 Semantic Retrieval
```

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| LLM Provider | Groq |
| LLM Framework | LangChain |
| Embeddings | Jina AI |
| Vector Database | FAISS |
| User Interface | Streamlit |
| Agent Framework | LangChain Agents |
| Safety | LLM-based Input and Output Guardrails |
| Observability | LangSmith |
| Environment Management | Python dotenv |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

## Project Structure

```text
hr_policy_rag_assistant/
│
├── hr_assistant/
│   ├── __init__.py
│   ├── agent.py
│   ├── config.py
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── gateway.py
│   ├── guardrails.py
│   ├── llm.py
│   ├── logger.py
│   ├── pipeline.py
│   ├── splitter.py
│   ├── tools.py
│   ├── tracing.py
│   └── vector_store.py
│
├── data/
│   └── hr_policy.txt
│
├── tests/
│
├── logs/
│
├── app.py
├── main.py
├── evaluate.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## How It Works

### 1. Document Processing
The HR policy document is loaded and divided into smaller, manageable text chunks using LangChain text splitters.

### 2. Embedding Generation
Jina AI embedding models convert the document chunks into numerical vector representations.

### 3. Vector Storage
The generated embeddings are stored in a FAISS index, enabling efficient similarity-based retrieval.

### 4. Query Processing
When a user submits a question, the input guardrail checks it for prompt injection attempts and unauthorized data requests.

### 5. Context Retrieval
The agent invokes the `search_hr_policy` tool, which retrieves the most relevant document chunks from FAISS.

### 6. Response Generation
The retrieved context is passed to the Groq-powered LLM to generate a relevant, context-grounded response.

### 7. Output Validation
A second safety check evaluates the generated response before displaying it to the user.

## Installation and Setup

### Prerequisites

- Python 3.11 or later (use a version compatible with your installed dependencies).
- Git
- Groq API key
- Jina AI API key

### 1. Clone the Repository

```bash
git clone https://github.com/bhargavi-0312/hr_policy_rag_assistant.git

cd hr_policy_rag_assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv basicragenv
```

Activate it on Windows:

```powershell
.\basicragenv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
JINA_API_KEY=your_jina_api_key

LANGSMITH_TRACING=false
LANGSMITH_PROJECT=hr-policy-rag-assistant
```

Never commit your `.env` file or expose API credentials publicly.

### 5. Run the Application

Launch the Streamlit application:

```bash
streamlit run app.py
```

Alternatively, run the command-line demonstration:

```bash
python main.py
```

The Streamlit application will be available at:

```text
http://localhost:8501
```

## Configuration

Application settings are centralized in `hr_assistant/config.py`.

| Parameter | Description |
|---|---|
| `LLM_MODEL_NAME` | Groq language model |
| `GUARD_MODEL_NAME` | Safety classification model |
| `EMBEDDING_MODEL_NAME` | Jina embedding model |
| `CHUNK_SIZE` | Maximum document chunk size |
| `CHUNK_OVERLAP` | Overlap between document chunks |
| `TOP_K_RESULTS` | Number of relevant chunks retrieved |
| `FAISS_INDEX_PATH` | Local FAISS index directory |

## Security and Guardrails

The application implements two levels of LLM-based safety validation.

**Input Guardrails**
- Detects prompt injection and jailbreak attempts.
- Prevents requests for another employee's private information.
- Restricts interactions to the HR assistant's intended purpose.

**Output Guardrails**
- Detects potential personal information disclosure.
- Prevents unauthorized approval promises.
- Checks for suspicious links and credential disclosure.
- Identifies discriminatory or toxic responses.

Unsafe requests or responses are blocked before proceeding.

## Deployment

The application is deployed using Streamlit Community Cloud.

**Live Application:** https://hrpolicyragassistant.streamlit.app/

Deployment workflow:

1. Push the project to GitHub.
2. Connect the GitHub repository to Streamlit Community Cloud.
3. Select `app.py` as the application entry point.
4. Configure API credentials using Streamlit Secrets.
5. Deploy the application.

## Future Enhancements

- Support for multiple HR policy documents.
- Document upload and dynamic indexing.
- Conversation memory and chat history management.
- Improved retrieval using hybrid search and reranking.
- Source citations for generated answers.
- Automated evaluation of retrieval and generation quality.
- Role-based access control and authentication.
- Containerization and CI/CD automation.

## Learning Outcomes

This project demonstrates practical implementation of:

- Retrieval-Augmented Generation (RAG).
- LLM and embedding model integration.
- Semantic search and vector databases.
- Agent-based workflows using LangChain.
- Prompt injection detection and LLM guardrails.
- Modular Python application development.
- LLM observability with LangSmith.
- Cloud deployment using Streamlit Community Cloud.

## Author

**Bhargavi Akula**

B.Tech – Computer Science and Engineering (AI)

GitHub: https://github.com/bhargavi-0312

---

*Built to make organizational HR policies more accessible through intelligent document retrieval and conversational AI.*
