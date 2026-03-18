from helpers import login_user


class TestUserAuthorization:

    def test_login_registered_user_successfully(self, registered_first_user):
        credentials = registered_first_user["credentials"]

        response = login_user(credentials["email"], credentials["password"])
        response_body = response.json()

        assert response.status_code == 201
        assert response_body["user"]["email"] == credentials["email"]
        assert "access_token" in response_body["token"]