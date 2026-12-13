import os
import pytest

# Configuration isolee pour les tests
os.environ["DATABASE_URL"] = "sqlite:///:memory:"
os.environ["SECRET_KEY"] = "test-secret-key"

from app import app, db
from models import Utilisateur, RoleUtilisateur


@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["MAIL_SUPPRESS_SEND"] = True

    with app.app_context():
        db.create_all()

        utilisateur = Utilisateur(
            nom="Utilisateur Test",
            email="test@example.com",
            role=RoleUtilisateur.USER
        )

        utilisateur.set_password("TestPassword123")
        db.session.add(utilisateur)
        db.session.commit()

    with app.test_client() as client:
        yield client

    with app.app_context():
        db.session.remove()
        db.drop_all()
