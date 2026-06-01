# ================================================================
# FILE: tests/api/test_create_booking.py
# PURPOSE: POST /booking - New booking create panna tests
#
# TEST CASES: 7
# ================================================================

import pytest
import jsonschema
from utils.api_client import APIClient
from utils.test_data import TestData
from utils.schemas import BOOKING_ID_SCHEMA


class TestCreateBooking:

    # ----------------------------------------------------------------
    # TEST 1: Valid data pottaa 200 varuthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.smoke
    def test_create_booking_returns_200(self, api_client):
        response = api_client.post("/booking", body=TestData.VALID_BOOKING)

        # 200 OK varaanumaa
        api_client.assert_status(response, 200)

    # ----------------------------------------------------------------
    # TEST 2: Response-la bookingid irukkaaa?
    # ----------------------------------------------------------------
    @pytest.mark.smoke
    def test_create_booking_returns_booking_id(self, api_client):
        response = api_client.post("/booking", body=TestData.VALID_BOOKING)
        body = api_client.get_json(response)

        # "bookingid" key irukkaanumaa
        assert "bookingid" in body, \
            f"'bookingid' not in response! Got: {body}"

        # bookingid number-a irukkaanumaa
        assert isinstance(body["bookingid"], int), \
            f"bookingid should be integer, got: {type(body['bookingid'])}"

        # bookingid positive number-a irukkaanumaa (0-ku mela)
        assert body["bookingid"] > 0, \
            f"bookingid should be > 0, got: {body['bookingid']}"

    # ----------------------------------------------------------------
    # TEST 3: Response correct schema-la irukkaaa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_create_booking_schema_validation(self, api_client):
        response = api_client.post("/booking", body=TestData.VALID_BOOKING)
        body = api_client.get_json(response)

        # BOOKING_ID_SCHEMA = {"bookingid": int, "booking": {...}}
        try:
            jsonschema.validate(instance=body, schema=BOOKING_ID_SCHEMA)
        except jsonschema.ValidationError as e:
            pytest.fail(f"Create booking schema failed: {e.message}")

    # ----------------------------------------------------------------
    # TEST 4: Response-la anuppina data same-a thirumbuthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_create_booking_data_matches_input(self, api_client):
        response = api_client.post("/booking", body=TestData.VALID_BOOKING)
        body = api_client.get_json(response)

        # Response-la irukka booking = anuppina data-a same-a irukkaanumaa
        returned_booking = body["booking"]

        assert returned_booking["firstname"] == TestData.VALID_BOOKING["firstname"], \
            "firstname does not match!"

        assert returned_booking["lastname"] == TestData.VALID_BOOKING["lastname"], \
            "lastname does not match!"

        assert returned_booking["totalprice"] == TestData.VALID_BOOKING["totalprice"], \
            "totalprice does not match!"

        assert returned_booking["depositpaid"] == TestData.VALID_BOOKING["depositpaid"], \
            "depositpaid does not match!"

    # ----------------------------------------------------------------
    # TEST 5: Multiple bookings create pannaa different IDs kidaikkuthaaa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_multiple_bookings_have_unique_ids(self, api_client):
        # 3 bookings create pannu
        id1 = api_client.get_json(
            api_client.post("/booking", body=TestData.VALID_BOOKING)
        )["bookingid"]

        id2 = api_client.get_json(
            api_client.post("/booking", body=TestData.VALID_BOOKING)
        )["bookingid"]

        id3 = api_client.get_json(
            api_client.post("/booking", body=TestData.VALID_BOOKING)
        )["bookingid"]

        # Ellaa IDs unique-aa irukkaanumaa - duplicates vendam
        all_ids = [id1, id2, id3]
        assert len(all_ids) == len(set(all_ids)), \
            f"Duplicate booking IDs found! IDs: {all_ids}"

    # ----------------------------------------------------------------
    # TEST 6: Create panna booking GET-la kandupidikkalaamaa?
    # (End-to-end flow test)
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_created_booking_is_retrievable(self, api_client):
        # Step 1: Create booking
        create_response = api_client.post("/booking", body=TestData.VALID_BOOKING)
        created_id = api_client.get_json(create_response)["bookingid"]

        # Step 2: Same ID-la GET pannu
        get_response = api_client.get(f"/booking/{created_id}")

        # 200 varaanumaa - booking kidaichaaa?
        api_client.assert_status(get_response, 200)

        # Correct data varuthaaa?
        fetched = api_client.get_json(get_response)
        assert fetched["firstname"] == TestData.VALID_BOOKING["firstname"], \
            "Created booking not retrievable or data mismatch!"

    # ----------------------------------------------------------------
    # TEST 7: Response time fast-aa?
    # ----------------------------------------------------------------
    @pytest.mark.regression
    def test_create_booking_response_time(self, api_client):
        response = api_client.post("/booking", body=TestData.VALID_BOOKING)
        api_client.assert_response_time(response, max_seconds=3.0)
