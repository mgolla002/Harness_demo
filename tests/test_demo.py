from demo.main import app


def test_home():
    r = app.test_client().get("/")
    assert r.status_code == 200
    assert b"Tokens are up to date" in r.data


def test_version():
    assert "version" in app.test_client().get("/version").get_json()