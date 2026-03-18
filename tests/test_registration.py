from data import PASSWORD
from generators import generate_email
from helpers import register_user


class TestUserRegistration:

    def test_register_new_user_successfully(self):
        email = generate_email()

        response = register_user(email, PASSWORD, PASSWORD)
        response_body = response.json()

        assert response.status_code == 201
        assert response_body["user"]["email"] == email
        assert "access_token" in response_body["access_token"]

    def test_register_existing_user_returns_error(self, registered_first_user):
        credentials = registered_first_user["credentials"]

        response = register_user(
            credentials["email"],
            credentials["password"],
            credentials["submit_password"],
        )
        response_body = response.json()

        assert response.status_code == 400
        assert response_body["message"] == "Почта уже используется"