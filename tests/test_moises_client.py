
import asyncio
import os
from unittest.mock import AsyncMock, patch
from moises.client import MoisesClient

@pytest.mark.asyncio
async def test_client_initialization():
    """Test that the client initializes properly."""
    client = MoisesClient("test-api-key")
    assert client.client.base_url == "https://api.moises.ai/v1"
    await asyncio.Future() # Simulate async cleanup
    await client.client.aclose()

@pytest.mark.asyncio
async def test_upload_file_success():
    """Test successful file upload by mocking the API response."""
    # Create a dummy file for testing
    dummy_file_path = "./test_audio.mp3"
    with open(dummy_file_path, "w") as f:
        f.write("DUMMY AUDIO DATA")
    
    # Mock the httpx client method
    with patch('moises.client.httpx.AsyncClient.post', AsyncMock(
        return_value=AsyncMock(
            status_code=200,
            json=lambda: {"downloadUrl": "https://temp.cdn/uploaded-file"}
        )
    )):
        client = MoisesClient("test-api-key")
        try:
            download_url = await client.upload_file(dummy_file_path)
            assert download_url == "https://temp.cdn/uploaded-file"
        finally:
            os.remove(dummy_file_path)

@pytest.mark.asyncio
@patch('moises.client.MoisesClient.client.get', new_callable=AsyncMock)
async def test_get_job_status_success(mock_get):
    """Test retrieving a job status successfully."""
    mock_get.return_value.raise_for_status.return_value = None
    mock_get.return_value.json.return_value = {
        "id": "test-job-id", 
        "status": "SUCCEEDED", 
        "name": "Test Job",
        "workflow": {"id": "w1", "name": "Test Workflow"},
        "workflowParams": {"inputUrl": "url"},
        "result": {"__root__": {"vocals": "url"}},
        "created_at": "2023-01-01T00:00:00Z"
    }
    client = MoisesClient("test-api-key")
    
    job = await client.get_job("test-job-id")
    assert job.status == "SUCCEEDED"
    assert job.id == "test-job-id"
    await client.client.aclose()
