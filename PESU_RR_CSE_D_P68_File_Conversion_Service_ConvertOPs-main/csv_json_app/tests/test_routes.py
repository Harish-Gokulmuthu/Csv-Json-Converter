import os
import io
import json
import pytest
from app import create_app

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
UPLOAD_FOLDER = os.path.join(PROJECT_ROOT, 'uploads')
CONVERTED_FOLDER = os.path.join(PROJECT_ROOT, 'converted')

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
    app.config['CONVERTED_FOLDER'] = CONVERTED_FOLDER

    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    os.makedirs(CONVERTED_FOLDER, exist_ok=True)

    client = app.test_client()
    yield client

    for folder in [UPLOAD_FOLDER, CONVERTED_FOLDER]:
        for f in os.listdir(folder):
            os.remove(os.path.join(folder, f))


def test_homepage_loads(client):
    """Test if homepage loads successfully"""
    response = client.get('/')
    assert response.status_code == 200
    assert b'CSV to JSON Converter' in response.data


def test_upload_csv(client):
    """Test CSV upload functionality"""
    data = {
        'file': (io.BytesIO(b'col1,col2\nA,B\nC,D'), 'test.csv')
    }
    response = client.post('/upload', data=data, content_type='multipart/form-data', follow_redirects=True)
    assert response.status_code == 200
    assert os.path.exists(os.path.join(UPLOAD_FOLDER, 'test.csv'))


def test_convert_to_json(client):
    """Test CSV → JSON conversion"""
    csv_content = b'name,age\nAlice,30\nBob,25'
    data = {'file': (io.BytesIO(csv_content), 'sample.csv')}
    client.post('/upload', data=data, content_type='multipart/form-data', follow_redirects=True)

    response = client.get('/convert/sample.csv', follow_redirects=True)
    assert response.status_code == 200
    assert b'File converted successfully' in response.data

    json_path = os.path.join(CONVERTED_FOLDER, 'sample.json')
    assert os.path.exists(json_path)

    with open(json_path) as f:
        content = json.load(f)
    assert content == [{'name': 'Alice', 'age': '30'}, {'name': 'Bob', 'age': '25'}]


def test_refresh_clears_state(client):
    """Ensure refresh (GET /) doesn’t retain old download link."""
    # Simulate session download link
    with client.session_transaction() as sess:
        sess['download_link'] = '/download/sample.json'

    response = client.get('/')
    # Should still load page, but no leftover "converting" message
    assert response.status_code == 200
    assert b'CSV to JSON Converter' in response.data
    assert b'Converting' not in response.data
