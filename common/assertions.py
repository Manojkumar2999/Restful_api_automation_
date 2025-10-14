def assert_status_code(response, expected):
    assert response.status_code == expected, f"Expected {expected}, got {response.status_code}"

def assert_response_field(json_body, field, expected_value):
    assert json_body.get(field) == expected_value, f"Expected {field} = {expected_value}, got {json_body.get(field)}"
