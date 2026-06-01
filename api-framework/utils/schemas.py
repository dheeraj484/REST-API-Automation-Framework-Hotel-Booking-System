# ================================================================
# FILE: utils/schemas.py
# PURPOSE: API response-oda expected structure (schema) define pannurom
#
# WHAT IS SCHEMA VALIDATION?
#   API response correct format-la irukkaaa illayaa check pannurom
#
# REAL LIFE EXAMPLE:
#   Zomato order response-la "order_id", "status", "items" irukkaanum
#   "order_id" number-a irukkaanum, "status" text-a irukkaanum
#   Adha check panradhu = Schema validation
#
# jsonschema library inda schemas use panni validate pannum
# ================================================================


# ----------------------------------------------------------------
# BOOKING SCHEMA - Single booking-oda expected structure
# ----------------------------------------------------------------
BOOKING_SCHEMA = {
    "type": "object",

    # Inda fields MUST irukkaanum - illana test fail
    "required": ["firstname", "lastname", "totalprice", "depositpaid", "bookingdates"],

    "properties": {
        # firstname = text, minimum 1 character
        "firstname":  {"type": "string", "minLength": 1},

        # lastname = text
        "lastname":   {"type": "string", "minLength": 1},

        # totalprice = number (integer)
        "totalprice": {"type": "integer"},

        # depositpaid = True or False only
        "depositpaid": {"type": "boolean"},

        # bookingdates = object with checkin + checkout
        "bookingdates": {
            "type": "object",
            "required": ["checkin", "checkout"],
            "properties": {
                "checkin":  {"type": "string"},  # Date as text "2025-01-15"
                "checkout": {"type": "string"}
            }
        },

        # additionalneeds = optional text field
        "additionalneeds": {"type": "string"}
    }
}


# ----------------------------------------------------------------
# BOOKING ID SCHEMA - Create booking response structure
# {"bookingid": 1, "booking": {...}}
# ----------------------------------------------------------------
BOOKING_ID_SCHEMA = {
    "type": "object",
    "required": ["bookingid", "booking"],
    "properties": {
        # bookingid = number
        "bookingid": {"type": "integer"},

        # booking = full booking object (same as BOOKING_SCHEMA)
        "booking": BOOKING_SCHEMA
    }
}


# ----------------------------------------------------------------
# TOKEN SCHEMA - Auth token response structure
# {"token": "abc123xyz"}
# ----------------------------------------------------------------
TOKEN_SCHEMA = {
    "type": "object",
    "required": ["token"],
    "properties": {
        # token = text, minimum 1 character
        "token": {"type": "string", "minLength": 1}
    }
}


# ----------------------------------------------------------------
# BOOKING LIST SCHEMA - All bookings list structure
# [{"bookingid": 1}, {"bookingid": 2}, ...]
# ----------------------------------------------------------------
BOOKING_LIST_SCHEMA = {
    # Array (list) of objects
    "type": "array",
    "items": {
        "type": "object",
        "required": ["bookingid"],
        "properties": {
            "bookingid": {"type": "integer"}
        }
    }
}
