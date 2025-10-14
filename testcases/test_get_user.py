import allure
from api.user_api import get_user, create_user
from common.data_generator import generate_user_data
from common.assertions import assert_status_code, assert_response_field


@allure.title("Get user details - valid user")
def test_get_user_success():
    user = generate_user_data()
    res = create_user(user)
    user_id = res.json()["data"]["id"]

    response = get_user(user_id)
    json_data = response.json()

    assert_status_code(response, 200)
    assert_response_field(json_data["data"], "username", user["username"])
    assert_response_field(json_data["data"], "email", user["email"])


@allure.title("Get user details - non-existent user")
def test_get_user_not_found():
    response = get_user(99999)
    json_data = response.json()

    assert_status_code(response, 404)
    assert_response_field(json_data, "msg", "user not found")


@allure.title("Get user details - invalid user_id (string)")
def test_get_user_invalid_id_string():
    response = get_user("abc")
    json_data = response.json()

    assert_status_code(response, 400)
    assert_response_field(json_data, "msg", "invalid user id")


@allure.title("Get user details - missing user_id (edge case)")
def test_get_user_missing_id():
    # Simulate by calling endpoint directly if applicable
    response = get_user("")  # Will hit /users/
    assert response.status_code in [400, 404]
