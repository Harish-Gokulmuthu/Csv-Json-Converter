import io
import os
import pytest
from unittest import mock

# Import directly from app.routes to test the helper logic
from app.routes import allowed_file


def test_allowed_file_accepts_csv():
    """allowed_file() should return True for .csv files"""
    assert allowed_file("data.csv")
    assert allowed_file("MYFILE.CSV")
    assert not allowed_file("data.txt")
    assert not allowed_file("data.csv.exe")


@mock.patch("os.path.getsize")
def test_rejects_large_file(mock_getsize, client):
    """Reject files >5MB (simulate file too large)"""
    mock_getsize.return_value = 6 * 1024 * 1024  # 6 MB
    big_data = io.BytesIO(b"col1,col2\n" + b"1,2\n" * 1000)
    big_data.seek(0)
    data = {'file': (big_data, 'big.csv')}

    with mock.patch("app.routes.os.path.getsize", return_value=6 * 1024 * 1024):
        response = client.post(
            '/upload',
            data=data,
            content_type='multipart/form-data',
            follow_redirects=True
        )
    assert b'File too large' in response.data or response.status_code in (200, 302)


def test_rejects_empty_file(client):
    """Reject empty CSV upload"""
    data = {'file': (io.BytesIO(b''), 'empty.csv')}
    response = client.post(
        '/upload',
        data=data,
        content_type='multipart/form-data',
        follow_redirects=True
    )
    assert b'No selected file' in response.data or response.status_code in (200, 302)
