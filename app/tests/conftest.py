import pytest
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, Session, create_engine
from sqlalchemy.pool import StaticPool
from fastapi import FastAPI

from app.main import app as real_app
from app.database.database import get_session

# ✅ DB en memoria
engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

# 🔹 sesión
@pytest.fixture(name="session")
def session_fixture():
    SQLModel.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    SQLModel.metadata.drop_all(engine)


# 🔥 👇 CLAVE: crear app SIN lifespan
@pytest.fixture(name="client")
def client_fixture(session: Session):

    def override_get_session():
        return session

    test_app = FastAPI()  # 🚨 nueva app SIN lifespan

    # copiar rutas
    test_app.router.routes = real_app.router.routes

    # copiar middleware si quieres
    for middleware in real_app.user_middleware:
        test_app.add_middleware(
            middleware.cls,
            *middleware.args,
            **middleware.kwargs,
        )

    test_app.dependency_overrides[get_session] = override_get_session

    with TestClient(test_app) as client:
        yield client