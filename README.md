# Grade calculator API (Lab 4 starter)

`POST /average` with a JSON body such as

    {"grades": [{"value": 14, "coef": 2}, {"value": 9, "coef": 1}]}

returns `{"average": 12.33, "status": "validated"}` (a module is validated
with an average of at least 10/20). `GET /health` returns `{"status": "ok"}`.

Run the tests: `pip install -r requirements-dev.txt` then `pytest`.
