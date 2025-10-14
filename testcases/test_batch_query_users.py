import allure
from api.user_api import query_users, create_user
from common.data_generator import generate_user_data
from common.assertions import assert_status_code, assert_response_field


@allure.title("Query users - valid search with keyword")
def test_query_users_with_keyword():
    user = generate_user_data()
    user["username"] = "testuser123"
    create_user(user)

    params = {"page": 1, "size": 10, "keyword": "testuser"}
    response = query_users(params)
    json_data = response.json()

    assert_status_code(response, 200)
    assert "list" in json_data["data"]
    assert isinstance(json_data["data"]["list"], list)


@allure.title("Query users - empty result page")
def test_query_users_empty_result():
    params = {"page": 999, "size": 10, "keyword": "zzzz"}
    response = query_users(params)
    json_data = response.json()

    assert_status_code(response, 200)
    assert json_data["data"]["list"] == []


@allure.title("Query users - invalid page number")
def test_query_users_invalid_page():
    params = {"page": -1, "size": 10}
    response = query_users(params)
    assert_status_code(response, 400)


@allure.title("Query users - long keyword edge case")
def test_query_users_long_keyword():
    long_keyword = "a" * 300
    params = {"page": 1, "size": 10, "keyword": long_keyword}
    response = query_users(params)
    assert response.status_code in [400, 200]
