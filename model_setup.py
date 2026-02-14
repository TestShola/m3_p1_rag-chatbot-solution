"""
Auto-detect LLM and embeddings for the RAG chatbot.
Preference: Anthropic > OpenAI > Ollama (local).
"""
import os
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv(usecwd=True))


def get_llm():
    """Return a LangChain chat model: Anthropic, OpenAI, or Ollama."""
    try:
        from langchain_anthropic import ChatAnthropic
        key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
        if key:
            return ChatAnthropic(
                model="claude-sonnet-4-20250514",
                api_key=key,
                max_tokens=1024,
            )
    except Exception:
        pass

    try:
        from langchain_openai import ChatOpenAI
        key = os.environ.get("OPENAI_API_KEY", "").strip()
        if key:
            return ChatOpenAI(model="gpt-4o-mini", max_tokens=1024)
    except Exception:
        pass

    try:
        from langchain_ollama import ChatOllama
        return ChatOllama(model="llama3.2", num_ctx=4096)
    except Exception:
        pass

    raise ValueError(
        "No LLM configured. Set ANTHROPIC_API_KEY or OPENAI_API_KEY in .env, or run Ollama locally."
    )


def get_embeddings():
    """Return a LangChain embeddings model for use with ChromaDB (optional)."""
    try:
        from langchain_openai import OpenAIEmbeddings
        key = os.environ.get("OPENAI_API_KEY", "").strip()
        if key:
            return OpenAIEmbeddings(openai_api_key=key)
    except Exception:
        pass

    # Default: local sentence-transformers (no API key)
    try:
        from langchain_community.embeddings import HuggingFaceEmbeddings
        return HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2",
            model_kwargs={"device": "cpu"},
        )
    except Exception:
        pass

    raise ValueError(
        "No embeddings available. Set OPENAI_API_KEY in .env or install sentence-transformers."
    )


if __name__ == "__main__":
    print("LLM:", get_llm())
    print("Embeddings:", get_embeddings())
