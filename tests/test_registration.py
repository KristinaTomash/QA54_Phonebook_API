from dataclasses import asdict

import pytest
import requests
from config import API_BASE_URL
from models.user import User

def test_registration_success(new_user):

    payload = asdict(new_user)
    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert "token" in body
    assert len(body["token"])>0

def test_registration_invalid_email():
    user = User(
        username="testgmail.com",
        password="Aa123456!"
    )
    payload = asdict(user)
    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert response.status_code == 400
    body = response.json()
    assert "username" in body["message"]
    assert body["status"] == 400
    assert body["error"] == "Bad Request"

def test_registration_invalid_password(unique_email):
    user = User(
        username=unique_email,
        password="aa123456!"
    )
    payload = asdict(user)
    response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
    assert response.status_code == 400
    body = response.json()
    assert "password" in body["message"]
    assert body["status"] == 400
    assert body["error"] == "Bad Request"


@pytest.mark.parametrize(
    "field,bad_value",
    [
        ("username", "testgmail.com"),
        ("password", "asdfghjqwe"),
        ("password", "Password1234"),
        ("password", "test$")
    ]
)

def test_registration_invalid_value(new_user,field,bad_value):
   payload = asdict(new_user)
   payload[field] = bad_value

   response = requests.post(f"{API_BASE_URL}/v1/user/registration/usernamepassword", json=payload)
   assert response.status_code == 400
   assert field in response.json()["message"]


#from Aleksandra
# @pytest.mark.parametrize(
#     "field,bad_value,error_message",
#     [
#         ("username", "emailgmail.com", "must be a well-formed email address"),
#         ("password", "adsfjhladg", 'At least 8 characters'),
#         ("password", "Password1234", 'At least 8 characters'),
#         ("password", "test$", 'At least 8 characters')
#     ]
# )
# def test_registration_invalid_value(new_user, field, bad_value, error_message):
#     payload = asdict(new_user)
#     payload[field] = bad_value
#
#     response = requests.post(
#         f"{API_BASE_URI}/v1/user/registration/usernamepassword", json=payload)
#
#     body = response.json()
#     assert field in body['message']
#     assert error_message in body['message'][field]
#     assert body['status'] == 400
#     assert body['error'].lower() == 'bad request'
