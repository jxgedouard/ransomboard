import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app()
    return app.test_client()

def test_health_endpoint(client):
    response = client.get("/health")
    data = response.get_json()
    assert response.status_code == 200
    assert data == {"status": "ok"}

def test_posts_endpoint(client):
    response = client.get("/api/posts")
    data = response.get_json()
    assert response.status_code == 200
    assert "posts" in data
    assert isinstance(data["posts"], list)

def test_groups_endpoint(client):
    response = client.get("/api/groups")
    data = response.get_json()
    assert response.status_code == 200
    assert "groups" in data
    assert type(data["groups"]) == list
    assert data["groups"] != []

def test_posts_filter_by_group(client):
    response = client.get("/api/posts?group=lockbit3")
    data = response.get_json()
    for post in data["posts"]:
        assert post["group_name"] == "lockbit3"