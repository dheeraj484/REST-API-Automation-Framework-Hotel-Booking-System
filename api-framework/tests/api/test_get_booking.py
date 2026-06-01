# ================================================================
# FILE: tests/api/test_get_booking.py
# PURPOSE: GET endpoints test pannurom - bookings vaanguvom
#
# ENDPOINTS TESTED:
#   GET /booking          -> Ellaa bookings list
#   GET /booking?firstname=Ravi -> Filter pannina bookings
#   GET /booking/{id}     -> Single booking details
#   GET /booking/99999    -> Invalid ID -> 404
#
# TEST CASES: 8
# ================================================================

import pytest
import jsonschema
from utils.api_client import APIClient
from utils.test_data import TestData
from utils.schemas import BOOKING_SCHEMA, BOOKING_LIST_SCHEMA


class TestGetBooking:

    # ----------------------------------------------------------------
    # TEST 1: Ellaa bookings list varuthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.smoke
    def test_get_all_bookings_returns_200(self, api_client):
        # GET /booking -> Ellaa bookings list varum
        response = api_client.get("/booking")

        # 200 OK varaanumaa
        api_client.assert_status(response, 200)

    # ----------------------------------------------------------------
    # TEST 2: Bookings list correct schema-la irukkaaa?
    # ----------------------------------------------------------------
    @pytest.mark.smoke
    def test_get_all_bookings_schema(self, api_client):
        response = api_client.get("/booking")
        body = api_client.get_json(response)

        # BOOKING_LIST_SCHEMA = [{"bookingid": number}, ...]
        try:
            jsonschema.validate(instance=body, schema=BOOKING_LIST_SCHEMA)
        except jsonschema.ValidationError as e:
            pytest.fail(f"Booking list schema wrong: {e.message}")

    # ----------------------------------------------------------------
    # TEST 3: Bookings list empty illayaa?
    # ----------------------------------------------------------------
    @pytest.mark.smoke
    def test_get_all_bookings_not_empty(self, api_client):
        response = api_client.get("/booking")
        bookings = api_client.get_json(response)

        # Kammi-la 1 booking-aavathu irukkaanumaa
        assert len(bookings) > 0, \
            "Bookings list is empty - expected at least 1 booking"

    # ----------------------------------------------------------------
    # TEST 4: Single booking correct details tharuthaaa?
    # booking_id fixture = test booking already create pannirukku
    # ----------------------------------------------------------------
    @pytest.mark.smoke
    def test_get_booking_by_id(self, api_client, booking_id):
        # GET /booking/{id} -> That booking details varum
        response = api_client.get(f"/booking/{booking_id}")

        # 200 OK varaanumaa
        api_client.assert_status(response, 200)

        # Correct booking details varuthaaa?
        body = api_client.get_json(response)

        # We created with VALID_BOOKING data - same data varaanumaa check pannu
        assert body["firstname"] == TestData.VALID_BOOKING["firstname"], \
            f"firstname mismatch! Expected '{TestData.VALID_BOOKING['firstname']}', got '{body['firstname']}'"

        assert body["totalprice"] == TestData.VALID_BOOKING["totalprice"], \
            f"totalprice mismatch! Expected {TestData.VALID_BOOKING['totalprice']}, got {body['totalprice']}"

    # ----------------------------------------------------------------
    # TEST 5: Single booking correct schema-la irukkaaa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_get_booking_schema_validation(self, api_client, booking_id):
        response = api_client.get(f"/booking/{booking_id}")
        body = api_client.get_json(response)

        # BOOKING_SCHEMA-ku match aaguthaaa?
        try:
            jsonschema.validate(instance=body, schema=BOOKING_SCHEMA)
        except jsonschema.ValidationError as e:
            pytest.fail(f"Booking schema validation failed: {e.message}")

    # ----------------------------------------------------------------
    # TEST 6: Invalid ID -> 404 varuthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_get_booking_invalid_id_returns_404(self, api_client):
        # 999999 = definitely illatha ID
        response = api_client.get("/booking/999999")

        # 404 Not Found varaanumaa
        api_client.assert_status(response, 404)

    # ----------------------------------------------------------------
    # TEST 7: Name filter work aaguthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_filter_bookings_by_firstname(self, api_client, booking_id):
        # GET /booking?firstname=Ravi -> Ravi bookings matrum varum
        response = api_client.get("/booking",
                                  params={"firstname": TestData.VALID_BOOKING["firstname"]})

        api_client.assert_status(response, 200)

        bookings = api_client.get_json(response)

        # Kammi-la 1 result-aavathu varaanumaa
        assert len(bookings) > 0, \
            f"Filter by firstname returned no results!"

    # ----------------------------------------------------------------
    # TEST 8: Response time acceptable-aa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_get_booking_response_time(self, api_client):
        response = api_client.get("/booking")
        api_client.assert_response_time(response, max_seconds=3.0)
