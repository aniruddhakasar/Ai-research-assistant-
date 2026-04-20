"""Query planner node for LangGraph agent."""
from typing import Dict, Any


def query_planner_node(state: Dict[str, Any]) -> Dict[str, Any]:
    """
    Decompose user query into sub-questions.
    
    Args:
        state: Current agent state
        
    Returns:
        Updated state with sub_queries field
    """
    # TODO: Use LLM to decompose query into sub-questions
    pass
