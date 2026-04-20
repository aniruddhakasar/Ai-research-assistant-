"""Conversation memory management."""
from typing import List, Dict, Any


class ConversationMemory:
    """Manage conversation history with window buffer."""

    def __init__(self, window_size: int = 10):
        """
        Initialize memory.
        
        Args:
            window_size: Number of recent messages to keep
        """
        self.window_size = window_size
        self.messages: List[Dict[str, str]] = []

    def add_message(self, role: str, content: str, citations: List[Dict] = None) -> None:
        """
        Add message to memory.
        
        Args:
            role: 'user' or 'assistant'
            content: Message content
            citations: Optional citations for assistant responses
        """
        msg = {
            'role': role,
            'content': content,
            'citations': citations or []
        }
        self.messages.append(msg)
        
        # Keep only recent messages
        if len(self.messages) > self.window_size * 2:
            self.messages = self.messages[-self.window_size:]

    def get_history(self) -> str:
        """
        Get formatted chat history.
        
        Returns:
            Formatted string of recent messages
        """
        # TODO: Format messages for prompt inclusion
        pass

    def clear(self) -> None:
        """Clear memory."""
        self.messages = []
