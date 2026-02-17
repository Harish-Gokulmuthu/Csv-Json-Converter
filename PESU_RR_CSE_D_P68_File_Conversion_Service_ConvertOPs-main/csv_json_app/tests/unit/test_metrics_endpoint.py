def test_metrics_endpoint(client):
    response = client.get('/metrics')
    assert response.status_code == 200
    data = response.json

    # Basic keys must exist
    assert "disk" in data
    assert "workers" in data
    assert "memory" in data

    # Disk metrics structure
    assert "total_gb" in data["disk"]
    assert "used_gb" in data["disk"]
    assert "free_gb" in data["disk"]

    # Worker metrics
    assert "workers_available" in data["workers"]

    # Memory metrics
    assert "app_memory_mb" in data["memory"]
