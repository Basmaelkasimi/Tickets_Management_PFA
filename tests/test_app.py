def test_home(client):
    response = client.get("/")
    assert response.status_code == 200


def test_login_page(client):
    response = client.get("/login")
    assert response.status_code == 200


def test_login_success(client):
    response = client.post("/login", data={
        "email": "test@example.com",
        "mot_de_passe": "TestPassword123"
    })

    assert response.status_code == 302
    assert response.headers["Location"].endswith(
        "/user/dashboard"
    )


def test_login_failure(client):
    response = client.post("/login", data={
        "email": "test@example.com",
        "mot_de_passe": "incorrect"
    })

    assert response.status_code == 200

    with client.session_transaction() as session:
        assert "_user_id" not in session


def test_dashboard_without_login(client):
    response = client.get("/user/dashboard")

    assert response.status_code == 302
    assert "/login" in response.headers["Location"]


def test_admin_access_denied(client):
    client.post("/login", data={
        "email": "test@example.com",
        "mot_de_passe": "TestPassword123"
    })

    response = client.get("/admin/dashboard")

    assert response.status_code in (302, 403)
