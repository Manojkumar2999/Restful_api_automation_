import allure
from api.user_api import create_user
from common.data_generator import generate_user_data
from common.assertions import assert_status_code, assert_response_field

@allure.title("Create user - Normal case")
def test_create_user_normal():
    user_data = generate_user_data()
    response = create_user(user_data)
    resp_json = response.json()

    assert_status_code(response, 200)
    assert_response_field(resp_json, "msg", "success")
    assert_response_field(resp_json["data"], "username", user_data["username"])
