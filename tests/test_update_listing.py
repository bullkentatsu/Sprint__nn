from data import UPDATED_LISTING_DATA
from helpers import update_listing


class TestUpdateListing:

    def test_update_listing_successfully(self, first_user_token, created_listing):
        listing_id = created_listing["id"]
        img1 = created_listing["img1"]

        response = update_listing(
            first_user_token,
            listing_id,
            UPDATED_LISTING_DATA,
            img1
        )
        response_body = response.json()

        assert response.status_code == 200
        assert response_body["id"] == listing_id
        assert response_body["name"] == UPDATED_LISTING_DATA["name"]

    def test_update_other_users_listing_returns_error(
        self,
        second_user_token,
        created_listing,
    ):
        listing_id = created_listing["id"]
        img1 = created_listing["img1"]

        response = update_listing(
            second_user_token,
            listing_id,
            UPDATED_LISTING_DATA,
            img1
        )
        response_body = response.json()

        assert response.status_code == 401
        assert response_body["message"] == "Оффер не найден или у вас нет прав на его редактирование"