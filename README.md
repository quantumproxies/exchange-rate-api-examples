# Exchange rates (Frankfurter/ECB) API — examples

Foreign-exchange rates from ECB reference data — one row per target currency.

**Live page, full schema & pricing → [quanticdata.io/collectors/exchange-rate-api/](https://quanticdata.io/collectors/exchange-rate-api/)**

Reads Frankfurter, a keyless API over the European Central Bank's published reference rates, and delivers one row per target currency: the rate from your base currency and the reference date. Pick the base and, optionally, a set of target currencies; pass a date for a historical day instead of the latest.

## Quick start (curl)

```bash
curl -X POST https://api.quanticdata.io/v1/scraper/collectors/exchange_rates/run \
  -H "Authorization: Bearer $QD_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"base": "USD", "max_results": 40}'
```

## Python

See [`example.py`](example.py):

```bash
export QD_API_KEY=qd_live_...   # https://quanticdata.io/
python3 example.py
```

## Inputs

- `base` (string) — Base currency (3-letter, default USD).
- `symbols` (array) — Currencies to convert to (empty = all available).
- `date` (string) — Historical date YYYY-MM-DD (omit for latest).
- `max_results` (integer) — How many currencies to deliver at most (1–50). You pay only for delivered currencies.

## Output — one row per rate

| field | type | description |
|---|---|---|
| `rank` | integer | 1-based position. |
| `currency` | string | Target currency code. |
| `rate` | number | Rate from base to this currency. |
| `base` | string | Base currency. |
| `date` | string | Reference date. |

## Pricing

**$0.0002 per delivered rate** ($0.2 per 1,000). A run that delivers nothing costs nothing, and failed rows are never billed. The $2/month free allowance covers roughly 10,000 rates — no card required.

## Links

- This collector: https://quanticdata.io/collectors/exchange-rate-api/
- All collectors: https://quanticdata.io/collectors/
- Docs: https://quanticdata.io/docs/
