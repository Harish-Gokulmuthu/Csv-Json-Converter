import io
import os

def test_upload_endpoint_returns_redirect(client):
    """Ensure upload route redirects properly and file gets saved"""
    data = {
        'file': (io.BytesIO(b"a,b,c\n1,2,3"), 'upload.csv')
    }
    response = client.post('/upload', data=data, content_type='multipart/form-data')

    # Redirect expected
    assert response.status_code == 302
    assert '/convert/' in response.headers['Location']

    # File should be saved to the upload folder
    uploaded_file_path = os.path.join(client.application.config['UPLOAD_FOLDER'], 'upload.csv')
    assert os.path.exists(uploaded_file_path)
