"""Grader node for evaluating chunk relevance."""
from typing import Dict, Any


def grader_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Grade each retrieved chunk for relevance.
    
    Args:
        state: Current agent state
        
    Returns:
        Updated state with graded_chunks field and retry_count
    """
    # TODO: Use LLM to score each chunk 0-1 based on relevance to query
    pass
