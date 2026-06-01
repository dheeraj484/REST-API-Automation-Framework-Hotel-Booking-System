# API Automation Framework - Hotel Booking

## என்ன test பண்றோம்?
**restful-booker.herokuapp.com** — Free hotel booking REST API
Browser இல்லாம directly server-கிட்ட test பண்றோம்

---

## Folder Structure
```
api-framework/
├── config/
│   └── config.py          ← URL, credentials settings
├── utils/
│   ├── api_client.py      ← GET, POST, PUT, PATCH, DELETE helper
│   ├── test_data.py       ← All test data one place
│   └── schemas.py         ← JSON schema validation rules
├── tests/api/
│   ├── test_auth.py           ← Login + Token tests (5)
│   ├── test_get_booking.py    ← GET endpoint tests (8)
│   ├── test_create_booking.py ← POST endpoint tests (7)
│   ├── test_update_booking.py ← PUT + PATCH tests (8)
│   └── test_delete_booking.py ← DELETE tests (5)
├── conftest.py    ← Common fixtures (token, booking_id)
├── pytest.ini     ← Test settings
└── requirements.txt
```

---

## Test Count
| File | Tests |
|------|-------|
| test_auth.py | 5 |
| test_get_booking.py | 8 |
| test_create_booking.py | 7 |
| test_update_booking.py | 8 |
| test_delete_booking.py | 5 |
| **Total** | **33 tests** |

---

## Run பண்ண
```bash
pip install -r requirements.txt

# All tests
pytest -v

# Smoke only
pytest -m smoke -v

# One file only
pytest tests/api/test_auth.py -v
```

---

## Tech Stack
Python | Pytest | Requests | JSONSchema | GitHub Actions
