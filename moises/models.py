from pydantic import BaseModel, Field
from typing import Optional, Dict, Any

class WorkflowParams(BaseModel):
    """Parameters specific to the workflow, e.g., inputUrl."""
    inputUrl: str
    # Add other workflow-specific parameters as needed
    
class JobResult(BaseModel):
    """Result mapping keys (e.g., 'vocals', 'accompaniments') to download URLs."""
    __root__: Dict[str, str]

class Job(BaseModel):
    """Defines the structure of a Moises job object."""
    id: str
    app: str
    workflow: str
    name: str
    status: str  # QUEUED | STARTED | SUCCEEDED | FAILED
    workflowParams: Dict[str, Any]
    result: Optional[JobResult] = None
    created_at: str
    started_at: Optional[str] = None
    completed_at: Optional[str] = None

# Placeholder for the combined result containing file paths and metadata
class JobDownloadResults(BaseModel):
    items: list[str]
    metadata: dict[str, Any] # e.g., {"vocals": "./vocals.wav", "bpm": "64"}

