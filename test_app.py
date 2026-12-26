import importlib

def test_home(tmp_path, monkeypatch):
    monkeypatch.setenv("DATA_DIR", str(tmp_path))
    monkeypatch.setenv("GREETING", "Hello from Test")

    import app
    importlib.reload(app)

    client = app.app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"Hello from Test! Visits: 1" in response.data
