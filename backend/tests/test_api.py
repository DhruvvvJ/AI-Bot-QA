import io
import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app


@pytest.mark.asyncio
async def test_health():
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as client:
        response = await client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}


@pytest.mark.asyncio
async def test_upload_no_file():
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as client:
        response = await client.post("/api/v1/upload")
        assert response.status_code == 422


@pytest.mark.asyncio
async def test_upload_wrong_file_type():
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as client:
        file = io.BytesIO(b"this is not a pdf")
        response = await client.post(
            "/api/v1/upload",
            files={"file": ("test.txt", file, "text/plain")}
        )
        assert response.status_code == 400
        assert response.json()["detail"] == "Only PDF files are supported."


@pytest.mark.asyncio
async def test_query_empty_question():
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as client:
        response = await client.post(
            "/api/v1/query",
            json={"question": "", "session_id": "fake-session"}
        )
        assert response.status_code == 400
        assert response.json()["detail"] == "Question cannot be empty."


@pytest.mark.asyncio
async def test_query_invalid_session():
    async with AsyncClient(
        transport=ASGITransport(app=app), base_url="http://test"
    ) as client:
        response = await client.post(
            "/api/v1/query",
            json={"question": "What is this?", "session_id": "non-existent-session"}
        )
        assert response.status_code == 404
        assert "No document found" in response.json()["detail"]