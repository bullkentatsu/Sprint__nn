from data import DEFAULT_LISTING_DATA
from helpers import create_listing


class TestCreateListing:

    def test_create_listing_successfully(self, first_user_token, image_file):
        response = create_listing(first_user_token, DEFAULT_LISTING_DATA, image_file)
        response_body = response.json()

        assert response.status_code == 201
        assert response_body["name"] == DEFAULT_LISTING_DATA["name"]
        assert response_body["category"] == DEFAULT_LISTING_DATA["category"]
        assert response_body["description"] == DEFAULT_LISTING_DATA["description"]