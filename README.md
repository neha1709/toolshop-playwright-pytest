# Toolshop Test Automation — Playwright + Pytest

End-to-end test framework for the [Practice Software Testing "Toolshop"](https://practicesoftwaretesting.com)
demo shop, written in Python with Playwright and pytest.

It tests the app at three levels:

| Layer | What it checks | Folder |
|---|---|---|
| **API** | The REST API directly: login, tokens, products, search, access rules | `tests/api` |
| **UI** | Real user journeys in the browser: login, search, cart | `tests/ui` |
| **Hybrid** | Gets the expected data from the API, then checks the screen shows it | `tests/hybrid` |

## Highlights

- **Page Object Model** – each screen is a class in `pages/`. Tests read like user steps and hold no selectors.
- **Stable locators** – uses the app's `data-test` attributes (`get_by_test_id`), not CSS classes or XPath.
- **API client** – one place for all endpoints (`api/toolshop_api.py`), built on Playwright's own request context.
- **Test data from the API** – tests ask the API for a product that is in stock instead of hard-coding IDs, so they survive data changes.
- **Log in once, reuse the session** – the customer logs in once per run and the browser session is saved (`storage_state`), so tests that need a logged-in user skip the login form.
- **Data-driven tests** – invalid login cases live in `test_data/invalid_logins.json` and run against both the UI and the API.
- **No fixed waits** – waits on real events (an API response, an element showing) instead of `sleep`.
- **Failure evidence** – screenshot, video and Playwright trace saved only for failed tests.
- **Config by environment** – URLs and accounts come from `.env`, so the same tests run on the public site, a local Docker copy, or CI.
- **CI pipeline** – GitHub Actions runs API, UI and hybrid suites as parallel jobs, in parallel inside each job (`pytest-xdist`), with one retry for flaky network issues, and uploads reports.

## Project structure

```
├── api/toolshop_api.py       # API client
├── config/settings.py        # URLs and accounts (from .env)
├── pages/                    # Page objects
├── test_data/                # Data files for data-driven tests
├── tests/
│   ├── api/                  # API tests
│   ├── ui/                   # Browser tests
│   └── hybrid/               # API + browser tests
├── conftest.py               # Shared fixtures (API client, logged-in page, ...)
├── pytest.ini                # Markers, reports, failure evidence
└── .github/workflows/        # CI pipeline
```

## Run it

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install chromium
cp .env.example .env               # optional

pytest                             # everything
pytest -m smoke                    # quick smoke set
pytest -m api                      # API only (no browser)
pytest -m "ui or hybrid" --headed  # watch the browser
pytest -n auto                     # run in parallel
pytest --browser firefox           # another browser
```

The report is written to `reports/report.html`. For a failed test, open its trace with:

```bash
python -m playwright show-trace test-results/<test-folder>/trace.zip
```

## Running against a local copy

Toolshop is open source and can run in Docker (see the
[practice-software-testing repo](https://github.com/testsmith-io/practice-software-testing)).
Start it, then set `BASE_URL` and `API_URL` in `.env` to the local addresses. No code changes are needed.

## Test design notes

- **Why API + UI?** API tests are fast and pinpoint backend issues. UI tests prove the user journey works.
  Hybrid tests catch the gap between them: correct data in the backend but the wrong thing on screen.
- **What is not automated (on purpose):** checkout payment and account registration change shared data on a
  public site. They are next on the list, run against a local Docker copy.
- **Flakiness policy:** one automatic retry in CI only. A test that needs the retry often gets investigated, not hidden.

## Next steps / ideas

- Registration flow: create a user through the API, then log in through the UI
- Full checkout (cart → sign in → address → payment) against a local Docker copy
- Admin tests (add a product in the admin screens, check it through the API)
- JSON schema checks for API responses
- Accessibility checks with `axe-playwright-python`
- Allure reporting
