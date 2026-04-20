"""Document loaders for PDF, URL, and image inputs."""
from typing import List, Dict, Any
from abc import ABC, abstractmethod


class BaseLoader(ABC):
    """Abstract base class for document loaders."""

    @abstractmethod
    def load(self, source: str) -> List[Dict[str, Any]]:
        """Load document from source and return list of chunks."""
        pass


class PDFLoader(BaseLoader):
    """Load documents from PDF files."""

    def load(self, source: str) -> List[Dict[str, Any]]:
        """
        Load PDF and extract text with metadata.
        
        Args:
            source: Path to PDF file
            
        Returns:
            List of document chunks with metadata
        """
        # TODO: Implement using PyMuPDF or PyPDF2
        pass


class URLLoader(BaseLoader):
    """Load documents from web URLs."""

    def load(self, source: str) -> List[Dict[str, Any]]:
        """
        Load webpage content and extract text.
        
        Args:
            source: URL to load
            
        Returns:
            List of document chunks with metadata
        """
        # TODO: Implement using BeautifulSoup and requests
        pass


class ImageLoader(BaseLoader):
    """Load and extract text from images (OCR)."""

    def load(self, source: str) -> List[Dict[str, Any]]:
        """
        Load image and extract text using OCR.
        
        Args:
            source: Path to image file
            
        Returns:
            List of document chunks with extracted text
        """
        # TODO: Implement using LLaVA or PaddleOCR
        pass
