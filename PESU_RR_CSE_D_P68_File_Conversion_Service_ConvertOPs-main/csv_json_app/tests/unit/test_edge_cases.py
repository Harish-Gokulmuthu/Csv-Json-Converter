import io
import os

def test_upload_no_file(client):
    response = client.post('/upload', data={})
    assert b'No file part' in response.data or response.status_code == 302

def test_upload_empty_filename(client):
    data = {'file': (io.BytesIO(b''), '')}
    response = client.post('/upload', data=data, content_type='multipart/form-data')
    assert b'No selected file' in response.data or response.status_code == 302

def test_upload_invalid_extension(client):
    data = {'file': (io.BytesIO(b'dummy'), 'data.txt')}
    response = client.post('/upload', data=data, content_type='multipart/form-data')
    assert b'Only .csv files are allowed' in response.data or response.status_code == 302

def test_convert_missing_file(client):
    response = client.get('/convert/missing.csv')
    assert b'File not found' in response.data or response.status_code == 302

def test_download_missing_file(client):
    response = client.get('/download/missing.json')
    assert b'File not found' in response.data or response.status_code == 302

def test_download_existing_file(client):
    converted_folder = os.path.join(os.getcwd(), 'converted')
    os.makedirs(converted_folder, exist_ok=True)
    json_path = os.path.join(converted_folder, 'dummy.json')

    with open(json_path, 'w') as f:
        f.write('[{"test": "ok"}]')

    response = client.get('/download/dummy.json')
    assert response.status_code == 200


def test_download_nonexistent_file(client):
    response = client.get('/download/does_not_exist.json', follow_redirects=True)
    assert b'File not found' in response.data

def test_invalid_conversion(client):
    response = client.get('/convert/nonexistent.csv', follow_redirects=True)
    assert b'File not found' in response.data

def test_download_redirect_for_missing_file(client):
    response = client.get('/download/nonexistent.json', follow_redirects=True)
    assert b'File not found' in response.data
