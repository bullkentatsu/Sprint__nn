from pathlib import Path

import pytest

from data import DEFAULT_LISTING_DATA, PASSWORD
from generators import generate_email
from helpers import create_listing, login_user, register_user


@pytest.fixture
def image_file(tmp_path):
    image_path = tmp_path / "test_image.jpg"
    image_path.write_bytes(
        b"\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x00\x00\x01\x00\x01\x00\x00\xff\xd9"
    )
    return image_path


@pytest.fixture
def first_user_credentials():
    return {
        "email": generate_email(),
        "password": PASSWORD,
        "submit_password": PASSWORD,
    }


@pytest.fixture
def second_user_credentials():
    return {
        "email": generate_email(),
        "password": PASSWORD,
        "submit_password": PASSWORD,
    }


@pytest.fixture
def registered_first_user(first_user_credentials):
    response = register_user(
        first_user_credentials["email"],
        first_user_credentials["password"],
        first_user_credentials["submit_password"],
    )
    return {
        "response": response,
        "credentials": first_user_credentials,
    }


@pytest.fixture
def registered_second_user(second_user_credentials):
    response = register_user(
        second_user_credentials["email"],
        second_user_credentials["password"],
        second_user_credentials["submit_password"],
    )
    return {
        "response": response,
        "credentials": second_user_credentials,
    }


@pytest.fixture
def first_user_token(registered_first_user):
    credentials = registered_first_user["credentials"]
    response = login_user(credentials["email"], credentials["password"])
    return response.json()["token"]["access_token"]


@pytest.fixture
def second_user_token(registered_second_user):
    credentials = registered_second_user["credentials"]
    response = login_user(credentials["email"], credentials["password"])
    return response.json()["token"]["access_token"]


@pytest.fixture
def created_listing(first_user_token, image_file):
    response = create_listing(first_user_token, DEFAULT_LISTING_DATA, image_file)
    return response.json()