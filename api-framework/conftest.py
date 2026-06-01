# ================================================================
# FILE: conftest.py
# PURPOSE: Ellaa tests-ku common fixtures (setup) inga irukku
#
# FIXTURES EXPLAIN:
#   api_client  -> APIClient object - ellaa tests share pannuvanga
#   auth_token  -> Login panni token vaangi tharum
#   booking_id  -> Test booking create panni ID tharum
#                  (update/delete tests-ku pre-condition)
# ================================================================

import pytest
from utils.api_client import APIClient
from utils.test_data import TestData


# ----------------------------------------------------------------
# API CLIENT FIXTURE
# scope="session" = Ellaa tests-ku-m oru object, don't recreate
# ----------------------------------------------------------------
@pytest.fixture(scope="session")
def api_client():
    # APIClient object create panni return pannu
    return APIClient()


# ----------------------------------------------------------------
# AUTH TOKEN FIXTURE
# Login panni token vaangi tharum
#
# WHAT IS A TOKEN?
#   Login aana podhu server oru "token" tharum
#   Adha every update/delete request-la anuppanum
#   "Naan already verify aana person" nu proof
#   Illana server "Unauthorized!" nu reject pannum
# ----------------------------------------------------------------
@pytest.fixture(scope="session")
def auth_token(api_client):
    # POST /auth with admin credentials
    response = api_client.post("/auth", body=TestData.ADMIN_CREDENTIALS)

    # Token vaangiko
    token = api_client.get_json(response).get("token")

    # Token kidaichaaa? illana ellaa dependent tests fail aaum
    assert token, "Could not get auth token - check admin credentials in .env"

    # APIClient-la token set pannu - pinna ellaa requests-ku automatic pogum
    api_client.set_auth_token(token)

    return token


# ----------------------------------------------------------------
# BOOKING ID FIXTURE
# Test-ku oru booking create panni ID tharum
# Update/Delete tests-ku itha use pannuvom
#
# WHY THIS FIXTURE?
#   Every test-la "first create, then test" ezhudha venda
#   Fixture oru thadavai create panni ID tharum - reuse pannalam
# ----------------------------------------------------------------
@pytest.fixture(scope="function")
def booking_id(api_client):
    # New booking create pannu
    response = api_client.post("/booking", body=TestData.VALID_BOOKING)

    # Response-la irukka bookingid vaangi return pannu
    booking_data = api_client.get_json(response)
    created_id = booking_data.get("bookingid")

    assert created_id, "Could not create test booking - fixture failed"

    # Test-ku ID kodu
    yield created_id

    # TEST MUDINJA - cleanup: booking delete pannu (test data clean pannuvom)
    # Try because booking already deleted irukkalaam (delete test case)
    try:
        api_client.delete(f"/booking/{created_id}")
    except Exception:
        pass  # Already deleted - no problem
