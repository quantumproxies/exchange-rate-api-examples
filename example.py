"""Minimal Exchange rates (Frankfurter/ECB) API call — one typed row per rate.

Docs & schema: https://quanticdata.io/collectors/exchange-rate-api/
"""
import json
import os

import requests

API = "https://api.quanticdata.io/v1/scraper/collectors/exchange_rates/run"
KEY = os.environ["QD_API_KEY"]  # https://quanticdata.io/

payload = {
        "base": "USD",
        "max_results": 40
    }

r = requests.post(
    API,
    headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"},
    json=payload,
    timeout=180,
)
r.raise_for_status()
data = r.json()["payload"]

for row in data["results"]:
    print(row.get("currency"), row.get("rate"), row.get("base"))
print(f"{len(data['results'])} rates, cost ${data['cost']}")
