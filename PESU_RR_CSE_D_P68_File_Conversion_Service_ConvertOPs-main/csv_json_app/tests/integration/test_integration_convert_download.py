import io

def test_convert_endpoint_redirects_and_flashes(client):
    """Integration: /upload → /convert — check flash and redirect"""
    # Step 1: upload CSV
    data = {'file': (io.BytesIO(b"name,age\nAlice,22"), 'sample.csv')}
    upload_resp = client.post('/upload', data=data, content_type='multipart/form-data', follow_redirects=False)
    assert upload_resp.status_code == 302
    assert '/convert/sample.csv' in upload_resp.headers['Location']

    # Step 2: convert route
    convert_resp = client.get('/convert/sample.csv', follow_redirects=True)
    assert convert_resp.status_code == 200
    assert b'File converted successfully' in convert_resp.data


def test_download_endpoint_serves_file(client):
    """Integration: /convert → /download — verify file download response"""
    # Upload and convert first
    data = {'file': (io.BytesIO(b"a,b\n1,2"), 'dl.csv')}
    client.post('/upload', data=data, content_type='multipart/form-data')
    client.get('/convert/dl.csv')

    # Now test download
    response = client.get('/download/dl.json')
    assert response.status_code == 200
    assert response.headers['Content-Type'].startswith('application/')
    assert 'attachment' in response.headers['Content-Disposition']
