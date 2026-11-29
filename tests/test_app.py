import importlib

import pytest


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("TODO_DB", str(tmp_path / "test.db"))
    import app as app_module

    importlib.reload(app_module)
    app_module.app.config["TESTING"] = True
    with app_module.app.test_client() as test_client:
        yield test_client


def page(response):
    return response.get_data(as_text=True)


def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Aucune tâche" in page(response)


def test_add_task(client):
    response = client.post(
        "/add",
        data={"title": "Apprendre Docker", "priority": "haute"},
        follow_redirects=True,
    )
    assert "Apprendre Docker" in page(response)
    assert "0 / 1" in page(response)


def test_empty_title_is_ignored(client):
    response = client.post(
        "/add", data={"title": "   ", "priority": "basse"}, follow_redirects=True
    )
    assert "Aucune tâche" in page(response)


def test_invalid_priority_falls_back_to_moyenne(client):
    response = client.post(
        "/add", data={"title": "Test", "priority": "nimportequoi"}, follow_redirects=True
    )
    assert "badge moyenne" in page(response)


def test_toggle_task(client):
    client.post("/add", data={"title": "Finir le projet", "priority": "moyenne"})
    response = client.post("/toggle/1", follow_redirects=True)
    assert "1 / 1" in page(response)


def test_delete_task(client):
    client.post("/add", data={"title": "A supprimer", "priority": "basse"})
    response = client.post("/delete/1", follow_redirects=True)
    assert "A supprimer" not in page(response)


def test_clear_done_tasks(client):
    client.post("/add", data={"title": "Tache 1", "priority": "basse"})
    client.post("/add", data={"title": "Tache 2", "priority": "basse"})
    client.post("/toggle/1")
    response = client.post("/clear", follow_redirects=True)
    assert "Tache 1" not in page(response)
    assert "Tache 2" in page(response)
