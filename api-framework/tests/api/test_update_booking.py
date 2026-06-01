# ================================================================
# FILE: tests/api/test_update_booking.py
# PURPOSE: PUT + PATCH endpoints test pannurom
#
# PUT   = Full update   (Ellaa fields replace pannu)
# PATCH = Partial update (Only specific fields maattu)
#
# IMPORTANT: Update/Delete panna TOKEN vennum!
#   auth_token fixture = Login panni token vaangi inject pannum
#
# TEST CASES: 8
# ================================================================

import pytest
from utils.api_client import APIClient
from utils.test_data import TestData


class TestUpdateBooking:

    # ----------------------------------------------------------------
    # TEST 1: PUT - Full update work aaguthaaa?
    # auth_token fixture = token automatically set aaum
    # booking_id fixture = test booking already create pannirukku
    # ----------------------------------------------------------------
    @pytest.mark.smoke
    def test_put_update_booking_returns_200(self, api_client, auth_token, booking_id):
        # PUT /booking/{id} with UPDATED_BOOKING data
        response = api_client.put(
            f"/booking/{booking_id}",
            body=TestData.UPDATED_BOOKING
        )

        # 200 OK varaanumaa
        api_client.assert_status(response, 200)

    # ----------------------------------------------------------------
    # TEST 2: PUT - Updated data correctly saved-aa?
    # ----------------------------------------------------------------
    @pytest.mark.smoke
    def test_put_update_data_is_saved(self, api_client, auth_token, booking_id):
        # Full update pannu
        api_client.put(
            f"/booking/{booking_id}",
            body=TestData.UPDATED_BOOKING
        )

        # GET panni updated data varuthaaa check pannu
        get_response = api_client.get(f"/booking/{booking_id}")
        updated_data = api_client.get_json(get_response)

        # Updated values correct-aa irukkaanumaa
        assert updated_data["firstname"] == TestData.UPDATED_BOOKING["firstname"], \
            f"firstname not updated! Got: '{updated_data['firstname']}'"

        assert updated_data["totalprice"] == TestData.UPDATED_BOOKING["totalprice"], \
            f"totalprice not updated! Got: {updated_data['totalprice']}"

    # ----------------------------------------------------------------
    # TEST 3: PUT without token -> 403 varuthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_put_without_token_returns_403(self, api_client, booking_id):
        # Temporarily token remove pannu
        # Save current headers
        original_cookie = api_client.session.headers.get("Cookie", "")

        # Token illama request anuppu
        api_client.session.headers.pop("Cookie", None)

        response = api_client.put(
            f"/booking/{booking_id}",
            body=TestData.UPDATED_BOOKING
        )

        # 403 Forbidden varaanumaa (unauthorized)
        api_client.assert_status(response, 403)

        # Token restore pannu
        if original_cookie:
            api_client.session.headers.update({"Cookie": original_cookie})

    # ----------------------------------------------------------------
    # TEST 4: PATCH - Partial update work aaguthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.smoke
    def test_patch_update_returns_200(self, api_client, auth_token, booking_id):
        # PATCH /booking/{id} - Only firstname + lastname maattu
        response = api_client.patch(
            f"/booking/{booking_id}",
            body=TestData.PARTIAL_UPDATE
        )

        # 200 OK varaanumaa
        api_client.assert_status(response, 200)

    # ----------------------------------------------------------------
    # TEST 5: PATCH - Only updated fields maandhaanumaa?
    #         Maatha fields same-a irukkaanumaa
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_patch_only_updates_specified_fields(self, api_client, auth_token, booking_id):
        # Before patch - current price save panniko
        before = api_client.get_json(api_client.get(f"/booking/{booking_id}"))
        price_before = before["totalprice"]

        # PATCH - Only name maattu (price maatala)
        api_client.patch(
            f"/booking/{booking_id}",
            body=TestData.PARTIAL_UPDATE   # Only firstname + lastname
        )

        # After patch - check panniko
        after = api_client.get_json(api_client.get(f"/booking/{booking_id}"))

        # Name updated-aa?
        assert after["firstname"] == TestData.PARTIAL_UPDATE["firstname"], \
            "firstname was not updated by PATCH!"

        # Price same-a irukkaanumaa (maatalai - PATCH is partial)
        assert after["totalprice"] == price_before, \
            f"totalprice should not change! Before: {price_before}, After: {after['totalprice']}"

    # ----------------------------------------------------------------
    # TEST 6: PATCH without token -> 403 varuthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_patch_without_token_returns_403(self, api_client, booking_id):
        original_cookie = api_client.session.headers.get("Cookie", "")
        api_client.session.headers.pop("Cookie", None)

        response = api_client.patch(
            f"/booking/{booking_id}",
            body=TestData.PARTIAL_UPDATE
        )

        api_client.assert_status(response, 403)

        if original_cookie:
            api_client.session.headers.update({"Cookie": original_cookie})

    # ----------------------------------------------------------------
    # TEST 7: Invalid booking ID update -> 405 varuthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_put_invalid_id_returns_405(self, api_client, auth_token):
        response = api_client.put(
            "/booking/999999",
            body=TestData.UPDATED_BOOKING
        )

        # 405 Method Not Allowed varaanumaa
        api_client.assert_status(response, 405)

    # ----------------------------------------------------------------
    # TEST 8: Update response time fast-aa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_update_response_time(self, api_client, auth_token, booking_id):
        response = api_client.put(
            f"/booking/{booking_id}",
            body=TestData.UPDATED_BOOKING
        )
        api_client.assert_response_time(response, max_seconds=3.0)
