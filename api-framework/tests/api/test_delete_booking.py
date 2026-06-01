# ================================================================
# FILE: tests/api/test_delete_booking.py
# PURPOSE: DELETE /booking/{id} endpoint tests
#
# TEST CASES: 5
# ================================================================

import pytest
from utils.api_client import APIClient
from utils.test_data import TestData


class TestDeleteBooking:

    # ----------------------------------------------------------------
    # TEST 1: Valid delete -> 201 varuthaaa?
    # (Inda API 201 tharum delete-ku - unusual but that's how it works)
    # ----------------------------------------------------------------
    @pytest.mark.smoke
    def test_delete_booking_returns_201(self, api_client, auth_token, booking_id):
        # DELETE /booking/{id}
        response = api_client.delete(f"/booking/{booking_id}")

        # 201 varaanumaa (inda API 201 tharum delete-ku - weird but correct)
        api_client.assert_status(response, 201)

    # ----------------------------------------------------------------
    # TEST 2: Delete panna booking GET-la 404 varaanumaa?
    # (Delete aana booking GET pannaa 404 varaanum - gone-aa confirm)
    # ----------------------------------------------------------------
    @pytest.mark.smoke
    def test_deleted_booking_not_found(self, api_client, auth_token):
        # Step 1: New booking create pannu
        create_resp = api_client.post("/booking", body=TestData.VALID_BOOKING)
        new_id = api_client.get_json(create_resp)["bookingid"]

        # Step 2: Delete pannu
        api_client.delete(f"/booking/{new_id}")

        # Step 3: Same ID-la GET pannu -> 404 varaanumaa?
        get_response = api_client.get(f"/booking/{new_id}")
        api_client.assert_status(get_response, 404)

    # ----------------------------------------------------------------
    # TEST 3: Token illama delete -> 403 varuthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_delete_without_token_returns_403(self, api_client, booking_id):
        # Token temporarily remove pannu
        original_cookie = api_client.session.headers.get("Cookie", "")
        api_client.session.headers.pop("Cookie", None)

        response = api_client.delete(f"/booking/{booking_id}")

        # 403 Forbidden varaanumaa
        api_client.assert_status(response, 403)

        # Token restore pannu
        if original_cookie:
            api_client.session.headers.update({"Cookie": original_cookie})

    # ----------------------------------------------------------------
    # TEST 4: Invalid ID delete -> 405 varuthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_delete_invalid_id_returns_405(self, api_client, auth_token):
        response = api_client.delete("/booking/999999")

        # 405 varaanumaa
        api_client.assert_status(response, 405)

    # ----------------------------------------------------------------
    # TEST 5: Delete response time fast-aa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_delete_response_time(self, api_client, auth_token):
        # New booking create panni delete pannu
        create_resp = api_client.post("/booking", body=TestData.VALID_BOOKING)
        new_id = api_client.get_json(create_resp)["bookingid"]

        response = api_client.delete(f"/booking/{new_id}")
        api_client.assert_response_time(response, max_seconds=3.0)
