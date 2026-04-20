"""Application configuration using Pydantic Settings."""
from functools import lru_cache
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Project
    PROJECT_NAME: str = "AI Research Assistant"
    VERSION: str = "1.0.0"
    DEBUG: bool = False

    # LLM Configuration
    ANTHROPIC_API_KEY: Optional[str] = None
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    LLM_MODEL: str = "claude-3-sonnet-20240229"
    LLM_TEMPERATURE: float = 0.7
    LLM_MAX_TOKENS: int = 2048

    # Database
    DATABASE_URL: str = "sqlite:///./data/research_assistant.db"
    DB_USER: Optional[str] = None
    DB_PASSWORD: Optional[str] = None

    # Vector Store & Retrieval
    FAISS_INDEX_PATH: str = "./data/faiss_index"
    BM25_CORPUS_PATH: str = "./data/bm25_corpus"
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"
    EMBEDDING_DEVICE: str = "cpu"  # cpu, cuda, mps
    EMBEDDING_BATCH_SIZE: int = 32

    # Retrieval parameters
    RETRIEVE_TOP_K: int = 6
    RETRIEVE_SCORE_THRESHOLD: float = 0.6
    RETRIEVE_NUM_CANDIDATES: int = 40
    DENSE_WEIGHT: float = 0.6
    SPARSE_WEIGHT: float = 0.4

    # Chunking
    CHUNK_SIZE: int = 512
    CHUNK_OVERLAP: int = 64

    # Agent parameters
    MAX_RETRIES: int = 2
    GRADER_THRESHOLD: float = 0.6
    MEMORY_WINDOW_SIZE: int = 10

    # API Configuration
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_RELOAD: bool = True

    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: Optional[str] = "./logs/app.log"

    # Document Classification
    ENABLE_DOC_CLASSIFIER: bool = True
    CLASSIFIER_MODEL_PATH: Optional[str] = "./models/doc_classifier.pkl"

    # Vision Models
    ENABLE_VISION_PARSING: bool = False
    VISION_MODEL: str = "llava"  # llava or paddleocr

    # Voice Input
    OPENAI_API_KEY: Optional[str] = None
    ENABLE_VOICE_INPUT: bool = False

    # Data paths
    RAW_DATA_PATH: str = "./data/raw"
    MODELS_PATH: str = "./models"

    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance."""
    return Settings()
