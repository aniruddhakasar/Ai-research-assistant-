"""Document ingestion endpoints."""
from fastapi import APIRouter, File, UploadFile, Form
from typing import Optional

router = APIRouter(prefix="/ingest", tags=["ingestion"])


@router.post("/file")
async def ingest_file(file: UploadFile = File(...), 
                     collection: Optional[str] = Form(None)):
    """
    Ingest a document file (PDF, DOCX, etc).
    
    Args:
        file: File to ingest
        collection: Optional collection name
        
    Returns:
        Job ID and status
    """
    # TODO: Implement file upload and processing
    pass


@router.post("/url")
async def ingest_url(url: str, collection: Optional[str] = None):
    """
    Ingest a web page from URL.
    
    Args:
        url: URL to ingest
        collection: Optional collection name
        
    Returns:
        Job ID and status
    """
    # TODO: Implement URL ingestion
    pass
