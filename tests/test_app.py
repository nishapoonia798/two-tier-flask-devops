
import pytest
from app.app import app


@pytest.fixture
def client():
    app.config['TESTING'] = True

    with app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get('/')

    assert response.status_code == 200
    assert b'html' in response.data.lower()


def test_health_check(client):
    response = client.get('/health')

    assert response.status_code == 200
    assert response.json == {"status": "healthy"}


def test_add_message_without_json(client):
    response = client.post('/messages')

    assert response.status_code == 400
    assert response.json == {"error": "JSON body is required"}


def test_add_message_without_required_fields(client):
    response = client.post(
        '/messages',
        json={"name": "Nisha"}
    )

    assert response.status_code == 400
    assert response.json == {
        "error": "Name and message are required"
    }

