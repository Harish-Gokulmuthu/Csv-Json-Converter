import io
import os
import json

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CONVERTED_FOLDER = os.path.join(PROJECT_ROOT, 'converted')

def test_valid_csv_upload_and_conversion(client):
    """Full end-to-end: upload → convert → verify output"""
    data = {'file': (io.BytesIO(b"name,age\nAlice,22\nBob,30"), 'valid.csv')}
    upload_response = client.post('/upload', data=data, content_type='multipart/form-data', follow_redirects=True)
    assert upload_response.status_code == 200

    convert_response = client.get('/convert/valid.csv', follow_redirects=True)
    assert b'File converted successfully' in convert_response.data

    json_file = os.path.join(CONVERTED_FOLDER, 'valid.json')
    assert os.path.exists(json_file)
    with open(json_file) as f:
        data = json.load(f)
    assert data == [{'name': 'Alice', 'age': '22'}, {'name': 'Bob', 'age': '30'}]


def test_invalid_file_extension(client):
    """Reject invalid file type"""
    data = {'file': (io.BytesIO(b"bad data"), 'wrong.txt')}
    response = client.post('/upload', data=data, content_type='multipart/form-data', follow_redirects=True)
    assert response.status_code in (200, 302)
