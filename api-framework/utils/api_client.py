# ================================================================
# FILE: utils/api_client.py
# PURPOSE: Ellaa API calls panna oru central helper class
#
# REAL LIFE EXAMPLE:
#   Zomato app-la order panra podhu - app server-kita pesudhu
#   "Idli 2, Dosa 1 vennum" nu request anupudhu
#   Server "OK, order placed!" nu response tharudhu
#   Athey maadiri - naamum server-kita request anuppi response check pannuvom
#
# WHAT IS REST API?
#   GET    = Data vaanga    (Menu kaatu)
#   POST   = Data create    (Order place pannu)
#   PUT    = Data update    (Order edit pannu)
#   DELETE = Data delete    (Order cancel pannu)
#   PATCH  = Partial update (Only quantity maattu)
# ================================================================

import requests
from config import Config


class APIClient:

    def __init__(self):
        # requests.Session = Oru persistent connection
        # Adha use pannaa cookies, headers automatically maintain aaum
        self.session = requests.Session()

        # Base URL save panniko
        self.base_url = Config.BASE_URL

        # Default headers - ellaa requests-ku-m idu pogum
        self.session.headers.update({
            "Content-Type": "application/json",  # JSON format-la anupurom
            "Accept": "application/json"          # JSON format-la vennum
        })

    # ----------------------------------------------------------------
    # SET AUTH TOKEN
    # Login aana podhu token kidaikkum - adha inga set pannuvom
    # Adha pinna ellaa requests-ku-m automatic-a pogum
    # ----------------------------------------------------------------
    def set_auth_token(self, token):
        # "Cookie: token=abc123" header add pannu
        # Inda header illana update/delete calls fail aaum
        self.session.headers.update({
            "Cookie": f"token={token}"
        })

    # ----------------------------------------------------------------
    # GET - Data vaanga
    # Example: GET /booking/1 -> Booking details varum
    # ----------------------------------------------------------------
    def get(self, endpoint, params=None):
        url = self.base_url + endpoint
        response = self.session.get(url, params=params)
        return response

    # ----------------------------------------------------------------
    # POST - New data create panna
    # Example: POST /booking -> New booking create aaum
    # ----------------------------------------------------------------
    def post(self, endpoint, body=None):
        url = self.base_url + endpoint
        # json=body means automatically JSON format-la convert pannி anuppu
        response = self.session.post(url, json=body)
        return response

    # ----------------------------------------------------------------
    # PUT - Existing data fully update panna
    # Example: PUT /booking/1 -> Booking 1 full update aaum
    # ----------------------------------------------------------------
    def put(self, endpoint, body=None):
        url = self.base_url + endpoint
        response = self.session.put(url, json=body)
        return response

    # ----------------------------------------------------------------
    # PATCH - Existing data partially update panna
    # Example: PATCH /booking/1 -> Only firstname update aaum
    # PUT vs PATCH:
    #   PUT   = Entire object replace pannu (ellaa fields vennum)
    #   PATCH = Only specific fields update pannu (one field pothum)
    # ----------------------------------------------------------------
    def patch(self, endpoint, body=None):
        url = self.base_url + endpoint
        response = self.session.patch(url, json=body)
        return response

    # ----------------------------------------------------------------
    # DELETE - Data delete panna
    # Example: DELETE /booking/1 -> Booking 1 delete aaum
    # ----------------------------------------------------------------
    def delete(self, endpoint):
        url = self.base_url + endpoint
        response = self.session.delete(url)
        return response

    # ----------------------------------------------------------------
    # HELPER: Response JSON-a return pannum
    # ----------------------------------------------------------------
    def get_json(self, response):
        # Response text-a Python dict-a convert pannu
        # Example: '{"bookingid": 1}' -> {"bookingid": 1}
        return response.json()

    # ----------------------------------------------------------------
    # HELPER: Status code correct-aa check pannum
    # ----------------------------------------------------------------
    def assert_status(self, response, expected):
        actual = response.status_code
        assert actual == expected, (
            f"\n Expected status: {expected}"
            f"\n Actual status  : {actual}"
            f"\n Response body  : {response.text[:300]}"
        )

    # ----------------------------------------------------------------
    # HELPER: Response time acceptable-aa check pannum
    # ----------------------------------------------------------------
    def assert_response_time(self, response, max_seconds=3.0):
        actual_time = response.elapsed.total_seconds()
        assert actual_time < max_seconds, (
            f"API too slow! Took {actual_time:.2f}s (max allowed: {max_seconds}s)"
        )
