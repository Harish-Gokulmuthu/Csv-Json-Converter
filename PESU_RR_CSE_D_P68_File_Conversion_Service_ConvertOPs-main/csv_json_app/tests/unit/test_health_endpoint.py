import pytest
from app import create_app

@pytest.fixture
def client():
    """Creates a test client for the Flask app."""
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_endpoint(client):
    """Ensure /health returns a 200 status and correct JSON."""
    response = client.get('/health')
    assert response.status_code == 200
    assert response.json == {"status": "healthy"}
