import allure
from api.user_api import create_user, update_user
from common.data_generator import generate_user_data
from common.assertions import assert_status_code, assert_response_field


@allure.title("Update user email - valid case")
def test_update_user_email_success():
    user = generate_user_data()
    res = create_user(user)
    user_id = res.json()["data"]["id"]

    response = update_user(user_id, email="newemail@test.com")
    json_data = response.json()

    assert_status_code(response, 200)
    assert_response_field(json_data, "msg", "success")


@allure.title("Update user email - invalid email format")
def test_update_user_invalid_email():
    user = generate_user_data()
    res = create_user(user)
    user_id = res.json()["data"]["id"]

    response = update_user(user_id, email="invalid-email")
    assert_status_code(response, 400)


@allure.title("Update user email - user not found")
def test_update_user_nonexistent_user():
    response = update_user(99999, email="new@x.com")
    assert_status_code(response, 404)


@allure.title("Update user email - missing email in payload")
def test_update_user_missing_email():
    user = generate_user_data()
    res = create_user(user)
    user_id = res.json()["data"]["id"]

    # Simulate missing email
    from requests import put
    from config.settings import get_base_url
    response = put(f"{get_base_url()}/api/v1/users/{user_id}", json={})

    assert_status_code(response, 400)
