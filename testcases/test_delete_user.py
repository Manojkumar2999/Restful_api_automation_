import allure
from api.user_api import create_user, delete_user
from common.data_generator import generate_user_data
from common.assertions import assert_status_code, assert_response_field


@allure.title("Delete user - valid case")
def test_delete_user_success():
    user = generate_user_data()
    res = create_user(user)
    user_id = res.json()["data"]["id"]

    response = delete_user(user_id)
    json_data = response.json()

    assert_status_code(response, 200)
    assert_response_field(json_data, "msg", "success")


@allure.title("Delete user - already deleted user")
def test_delete_user_already_deleted():
    user = generate_user_data()
    res = create_user(user)
    user_id = res.json()["data"]["id"]
    delete_user(user_id)  # First delete

    response = delete_user(user_id)  # Delete again
    assert_status_code(response, 404)


@allure.title("Delete user - non-existent user")
def test_delete_user_nonexistent():
    response = delete_user(99999)
    assert_status_code(response, 404)


@allure.title("Delete user - invalid user_id (negative number)")
def test_delete_user_invalid_id():
    response = delete_user(-1)
    assert_status_code(response, 400)
