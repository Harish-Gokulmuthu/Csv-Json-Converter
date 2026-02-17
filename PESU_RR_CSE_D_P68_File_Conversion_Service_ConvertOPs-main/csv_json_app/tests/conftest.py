import pytest
import sys
import os
import shutil

# Add project root to sys.path so "app" can be imported
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, PROJECT_ROOT)

from app import create_app


@pytest.fixture(scope="session")
def app():
    """Create a single Flask app instance for all tests."""
    app = create_app()
    app.config['TESTING'] = True
    app.config['UPLOAD_FOLDER'] = os.path.join(PROJECT_ROOT, 'uploads')
    app.config['CONVERTED_FOLDER'] = os.path.join(PROJECT_ROOT, 'converted')
    return app


@pytest.fixture()
def client(app):
    """Provide a test client for routes."""
    with app.test_client() as client:
        yield client


@pytest.fixture(autouse=True)
def clean_test_folders():
    """Automatically clean upload/converted folders before each test."""
    for folder in ('uploads', 'converted'):
        if os.path.exists(folder):
            shutil.rmtree(folder)
        os.makedirs(folder, exist_ok=True)
    yield
    # Cleanup after test (for extra safety)
    for folder in ('uploads', 'converted'):
        if os.path.exists(folder):
            for f in os.listdir(folder):
                try:
                    os.remove(os.path.join(folder, f))
                except Exception:
                    pass
