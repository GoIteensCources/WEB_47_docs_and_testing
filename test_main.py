import pytest_asyncio
from fastapi.testclient import TestClient
from main import app, get_db
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine, async_sessionmaker
from models.notes import Note, Base

SQLALCHEMY_DB_NAME = f"sqlite+aiosqlite:///:memory:"

async_engine_test: AsyncEngine = create_async_engine(SQLALCHEMY_DB_NAME, echo=True)
TestingSession = async_sessionmaker(bind=async_engine_test, expire_on_commit=False)


@pytest_asyncio.fixture(scope="function", autouse=True)
async def setup_database():
    async with async_engine_test.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)

    yield


# Dependency: сесія БД для FastAPI
async def override_get_db():
    async with TestingSession() as session:
        yield session


app.dependency_overrides[get_db] = override_get_db

# ==================================================
client = TestClient(app)


def test_greeting():
    response = client.get("/greeting")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, World!"}


def test_create_note():
    response = client.post("/notes/", json={"name": "Test", "description": "TEstNOte"})

    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test"
    assert data["description"] == "TEstNOte"
    assert data["done"] is False


def test_get_list():
    response = client.get("/notes")
    assert response.status_code == 200
    data = response.json()
    # assert data["count"] == 3
    assert "notes" in data
    assert "count" in data
