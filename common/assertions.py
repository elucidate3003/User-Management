def assert_response_code(expected_code, actual_code):
    assert expected_code == actual_code, f"Expected {expected_code}, but got {actual_code}"

def assert_response_structure(expected_keys, actual_response):
    for key in expected_keys:
        assert key in actual_response, f"Key {key} not found in response"
