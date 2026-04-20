"""Agent state definition for LangGraph."""
from typing import List, Dict, Any, Optional
from typing_extensions import TypedDict


class AgentState(TypedDict):
    """
    State schema for the LangGraph agent.
    
    All graph nodes receive and update this state.
    """
    # Original query
    query: str
    
    # Decomposed sub-questions
    sub_queries: List[str]
    
    # Raw retrieval results
    retrieved_chunks: List[Dict[str, Any]]
    
    # Graded chunks with scores
    graded_chunks: List[Dict[str, Any]]
    
    # Retry tracking
    retry_count: int
    
    # Compressed context for LLM
    context: str
    
    # Final answer with citations
    final_answer: str
    
    # Error tracking
    error: Optional[str]
