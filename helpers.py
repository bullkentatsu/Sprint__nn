import urllib3

import requests
from requests_toolbelt.multipart.encoder import MultipartEncoder

from data import BASE_URL


urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def register_user(email, password, submit_password):
    payload = {
        "email": email,
        "password": password,
        "submitPassword": submit_password,
    }
    return requests.post(
        f"{BASE_URL}/signup",
        json=payload,
        verify=False
    )


def login_user(email, password):
    payload = {
        "email": email,
        "password": password,
    }
    return requests.post(
        f"{BASE_URL}/signin",
        json=payload,
        verify=False
    )


def create_listing(token, listing_data, image_path):
    with open(image_path, "rb") as image_file:
        multipart_data = MultipartEncoder(
            fields={
                "name": listing_data["name"],
                "category": listing_data["category"],
                "condition": listing_data["condition"],
                "city": listing_data["city"],
                "description": listing_data["description"],
                "price": listing_data["price"],
                "images": ("image.jpg", image_file, "image/jpeg"),
            }
        )

        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": multipart_data.content_type,
        }

        return requests.post(
            f"{BASE_URL}/create-listing",
            headers=headers,
            data=multipart_data,
            verify=False
        )


def update_listing(token, listing_id, listing_data, img1, img2="null", img3="null"):
    multipart_data = MultipartEncoder(
        fields={
            "name": listing_data["name"],
            "category": listing_data["category"],
            "condition": listing_data["condition"],
            "city": listing_data["city"],
            "description": listing_data["description"],
            "price": listing_data["price"],
            "img1": img1,
            "img2": img2,
            "img3": img3,
        }
    )

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": multipart_data.content_type,
    }

    return requests.patch(
        f"{BASE_URL}/update-offer/{listing_id}",
        headers=headers,
        data=multipart_data,
        verify=False
    )


def delete_listing(token, listing_id):
    headers = {
        "Authorization": f"Bearer {token}",
    }
    return requests.delete(
        f"{BASE_URL}/listings/{listing_id}",
        headers=headers,
        verify=False
    )