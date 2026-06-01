# ================================================================
# FILE: tests/api/test_auth.py
# PURPOSE: Authentication (Login + Token) tests
#
# WHAT IS AUTH TESTING?
#   API-la sensitive operations panna (update, delete)
#   Token verify pannuvanga - "Nee valid user-aa?" check pannuvanga
#   Inda tests token generation correct-aa illayaa check pannudhuu
#
# TEST CASES:
#   1. Valid credentials -> Token kidaikkuthaaa?
#   2. Wrong credentials -> Error varuthaaa?
#   3. Token format correct-aa?
#   4. Missing credentials -> Error varuthaaa?
# ================================================================

import pytest
import jsonschema
from utils.api_client import APIClient
from utils.test_data import TestData
from utils.schemas import TOKEN_SCHEMA


class TestAuthentication:

    # ----------------------------------------------------------------
    # TEST 1: Valid credentials -> Token kidaikkuthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.smoke
    def test_valid_login_returns_token(self, api_client):
        # POST /auth with correct username + password
        response = api_client.post("/auth", body=TestData.ADMIN_CREDENTIALS)

        # 200 OK varaanumaa
        api_client.assert_status(response, 200)

        # Response body-la "token" key irukkaanumaa
        body = api_client.get_json(response)
        assert "token" in body, \
            f"'token' key not found in response! Got: {body}"

        # Token empty illayaa?
        assert len(body["token"]) > 0, \
            "Token is empty!"

    # ----------------------------------------------------------------
    # TEST 2: Token correct schema-la irukkaaa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_token_response_schema(self, api_client):
        response = api_client.post("/auth", body=TestData.ADMIN_CREDENTIALS)
        body = api_client.get_json(response)

        # TOKEN_SCHEMA-ku match aaguthaaa?
        # {"token": "string"} format-la irukkaanumaa
        try:
            jsonschema.validate(instance=body, schema=TOKEN_SCHEMA)
        except jsonschema.ValidationError as e:
            pytest.fail(f"Token schema validation failed: {e.message}")

    # ----------------------------------------------------------------
    # TEST 3: Wrong credentials -> "Bad credentials" varuthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_wrong_credentials_returns_error(self, api_client):
        response = api_client.post("/auth", body=TestData.WRONG_CREDENTIALS)
        body = api_client.get_json(response)

        # "Bad credentials" message varaanumaa
        # (inda API 200 tharum but "Bad credentials" message tharum - API design issue)
        assert "Bad credentials" in body.get("reason", ""), \
            f"Expected 'Bad credentials', got: {body}"

    # ----------------------------------------------------------------
    # TEST 4: Empty body -> Error varuthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_empty_credentials_returns_error(self, api_client):
        # Empty dict anuppu - username/password illai
        response = api_client.post("/auth", body={})
        body = api_client.get_json(response)

        # Token illama error varaanumaa
        assert "token" not in body, \
            "Should not return token for empty credentials!"

    # ----------------------------------------------------------------
    # TEST 5: Auth API response time fast-aa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_auth_response_time(self, api_client):
        response = api_client.post("/auth", body=TestData.ADMIN_CREDENTIALS)

        # 3 seconds-ku ullayaa varaanumaa
        api_client.assert_response_time(response, max_seconds=3.0)
