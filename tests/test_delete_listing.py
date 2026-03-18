from helpers import delete_listing


class TestDeleteListing:

    def test_delete_listing_successfully(self, first_user_token, created_listing):
        listing_id = created_listing["id"]

        response = delete_listing(first_user_token, listing_id)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body["message"] == "Объявление удалено успешно"