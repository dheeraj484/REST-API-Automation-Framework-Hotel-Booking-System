# ================================================================
# FILE: utils/test_data.py
# PURPOSE: Tests-la use panna fake data ellam inga irukku
#
# WHY SEPARATE FILE?
#   Test files-la hardcode pannaa - naalaiku maatha kastam
#   Oru idam-la ellaa data irundha - manage panna easy
#
# WHAT IS A BOOKING?
#   restful-booker.herokuapp.com = Hotel booking API
#   Oru booking = {guest name, price, dates, breakfast included?}
# ================================================================


class TestData:

    # ----------------------------------------------------------------
    # VALID BOOKING - Correct data, create panna use pannuvom
    # ----------------------------------------------------------------
    VALID_BOOKING = {
        "firstname": "Ravi",
        "lastname": "Kumar",
        "totalprice": 150,          # Room price (number)
        "depositpaid": True,        # Deposit paid-aa? (True/False)
        "bookingdates": {
            "checkin": "2025-01-15",   # Check-in date
            "checkout": "2025-01-20"   # Check-out date
        },
        "additionalneeds": "Breakfast"  # Extra request
    }

    # ----------------------------------------------------------------
    # UPDATED BOOKING - PUT test-la full update panna use pannuvom
    # ----------------------------------------------------------------
    UPDATED_BOOKING = {
        "firstname": "Priya",
        "lastname": "Sharma",
        "totalprice": 200,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2025-02-01",
            "checkout": "2025-02-05"
        },
        "additionalneeds": "Lunch"
    }

    # ----------------------------------------------------------------
    # PARTIAL UPDATE - PATCH test-la only some fields update panna
    # ----------------------------------------------------------------
    PARTIAL_UPDATE = {
        "firstname": "Arun",    # Only name maathurom
        "lastname": "Raj"
    }

    # ----------------------------------------------------------------
    # INVALID BOOKING - Negative tests-ku use pannuvom
    # Required fields missing - server 400/500 tharaanum
    # ----------------------------------------------------------------
    INVALID_BOOKING_MISSING_NAME = {
        # firstname, lastname missing!
        "totalprice": 100,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2025-03-01",
            "checkout": "2025-03-05"
        }
    }

    # ----------------------------------------------------------------
    # ADMIN CREDENTIALS - Token generate panna
    # ----------------------------------------------------------------
    ADMIN_CREDENTIALS = {
        "username": "admin",
        "password": "password123"
    }

    # ----------------------------------------------------------------
    # WRONG CREDENTIALS - Auth failure test panna
    # ----------------------------------------------------------------
    WRONG_CREDENTIALS = {
        "username": "wronguser",
        "password": "wrongpassword"
    }

    # ----------------------------------------------------------------
    # FILTER DATA - Booking filter panna use pannuvom
    # ----------------------------------------------------------------
    FILTER_BY_NAME = {
        "firstname": "Ravi"
    }
