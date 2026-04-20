"""Sparse retrieval using BM25."""
from typing import List, Dict, Any


class SparseRetriever:
    """Retrieve documents using sparse keyword-based retrieval (BM25)."""

    def __init__(self, bm25_corpus, 
                 id_to_metadata: Dict[str, Dict] = None):
        """
        Initialize sparse retriever.
        
        Args:
            bm25_corpus: Trained BM25 corpus (rank_bm25)
            id_to_metadata: Mapping from chunk IDs to metadata
        """
        self.bm25_corpus = bm25_corpus
        self.id_to_metadata = id_to_metadata or {}

    def retrieve(self, query: str, top_k: int = 20) -> List[Dict[str, Any]]:
        """
        Retrieve top-k documents using BM25 scoring.
        
        Args:
            query: Query text
            top_k: Number of results to return
            
        Returns:
            List of {
                'chunk_id': str,
                'text': str,
                'score': float,
                'metadata': dict
            }
        """
        # TODO: Tokenize query, score with BM25, return results
        pass

    def __call__(self, query: str, top_k: int = 20) -> List[Dict[str, Any]]:
        """Make retriever callable."""
        return self.retrieve(query, top_k)
