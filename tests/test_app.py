from fastapi.testclient import TestClient
from App.main import app
from App.database import Base, get_db
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

TEST_DATABASE_URL = "mysql+pymysql://root:root@localhost/ecommerce_test"


test_engine = create_engine(TEST_DATABASE_URL, echo=True)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

Base.metadata.create_all(bind=test_engine)

client = TestClient(app)

def test_create_user():
    response = client.post("/users/", json={
        "username": "anu12434j",
        "email": "anuj12434@example.com",
        "password": "anuj",
        "role": "admin"
    })
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "anu12434j"
    assert data["email"] == "anuj12434@example.com"
    assert "id" in data

# def test_create_duplicate_user():
#     client.post("/users/", json={
#         "username": "anuj",
#         "email": "dhruv@example.com",
#         "password": "dhruv",
#         "role": "admin"
#     })
#     response = client.post("/users/", json={
#         "username": "dhruv",
#         "email": "dhruv@example.com",
#         "password": "dhruv",
#         "role": "admin"
#     })
#     assert response.status_code == 400

def test_get_user():
    response = client.post("/users/", json={
        "username": "dhruv21243",
        "email": "dhruv21243@example.com",
        "password": "dhruv",
        "role": "admin"
    })
    print(response.json())
    user_id = response.json()["id"]
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == user_id
