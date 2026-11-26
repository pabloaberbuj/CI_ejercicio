import pytest
from application.api_client import APIClient


@pytest.fixture
def api_client():
    """Fixture para inicializar el cliente de la API."""
    return APIClient(base_url="https://jsonplaceholder.typicode.com")


def test_get_users(api_client):
    users = api_client.get_users()
    assert isinstance(users, list)
    assert len(users) > 0
    assert "name" in users[0]


def test_create_post(api_client):
    new_post = api_client.create_post(user_id=1, title="Test Post",
                                      body="This is a test post.")
    assert isinstance(new_post, dict)
    assert new_post["title"] == "Test Post"
    assert new_post["body"] == "This is a test post."
    assert new_post["userId"] == 1


def test_get_posts_count(api_client):
    count = api_client.get_posts_count()
    assert isinstance(count, int)
    assert count > 0
