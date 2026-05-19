# Moises Python SDK

[![PyPI version](https://badge.fury.io/py/moises.svg)](https://pypi.org/project/moises/)
[![PyPI license](https://badge.fury.io/license/moises)](https://pypi.org/project/moises/#license)
[![Python Version](https://img.shields.io/pypi/badge/moises/pyproject.toml)](https://www.python.org/)

The official Python SDK for the Moises Developer Platform. Easily isolate vocals, drums, bass, and other audio stems from multi-track audio, all with simple, asynchronous Python calls.

## 🚀 Quick Start Guide

Before you begin, ensure you have installed the required libraries.

```bash
pip install moises
```

### Example: Processing a Folder

To process an entire folder of audio files (e.g., all `.mp3` files in `./songs`) and save the stems to a local directory, follow these steps:

```python
import asyncio
from moises import MoisesClient

API_KEY = "your-api-key"
INPUT_FOLDER = "./songs"
OUTPUT_FOLDER = "./stems"
WORKFLOW = "moises/stems-vocals-drums-bass-other"

async def main():
    # Use the async context manager for ensuring secure client closure
    async with MoisesClient(api_key=API_KEY) as moises:
        try:
            # Process all files in the input folder
            status = await moises.process_folder(
                workflow=WORKFLOW,
                input_folder=INPUT_FOLDER,
                output_folder=OUTPUT_FOLDER,
                # Optional: control how many files are processed concurrently
                options={"concurrency": 5} 
            )
            print(f"Processing status: {status}")
        except Exception as e:
            print(f"An error occurred during processing: {e}")


if __name__ == "__main__":
    asyncio.run(main())
```

## 🛠️ API Reference

The `MoisesClient` class provides asynchronous methods matching the core developer platform functionalities.

### `MoisesClient(api_key: str)`

Initializes the client instance with your required API key.

### `upload_file(file_location: str) -> str`

Uploads a local audio file to Moises' temporary file server.

**Returns:** The temporary, accessible download URL for the uploaded file.

### `add_job(job_name: str, workflow_name: str, params: Dict[str, Any]) -> str`

Creates a new job job. Use this when you have a specific input URL and parameters that bypass simple file uploads (e.g., streaming inputs).

**Returns:** The unique job ID (`str`) assigned by the Moises API.

### `get_job(job_id: str) -> Job`

Retrieves the current status and metadata for a specified job.

**Returns:** A validated `Job` object (Pydantic model). It includes `status` (`SUCCEEDED`, `FAILED`, etc.).

### `wait_for_job_completion(job_id: str) -> Job`

Polls the API repeatedly until the job status is terminal (`SUCCEEDED` or `FAILED`).

**Returns:** The final, realized `Job` object.

### `list_jobs(status: Optional[list[str]] = None, workflow: Optional[list[str]] = None) -> list[Job]`

Lists all jobs associated with your account, allowing filtering by status or workflow.

**Returns:** A list of `Job` objects.

### `process_folder(workflow: str, input_folder: str, output_folder: str, options: Optional[Dict[str, int]] = None) -> str`

The primary workflow function. Processes all media files within a folder sequentially, managing lifecycle, and cleans up resources upon completion.

## 🧩 Dependencies

This library requires `httpx` for asynchronous HTTP requests and `pydantic` for robust data modeling.

**Requires Python 3.13+**
