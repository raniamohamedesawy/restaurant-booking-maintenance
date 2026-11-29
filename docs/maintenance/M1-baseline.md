# Milestone 1 — System Baseline and Understanding

**Project:** Software Maintenance — Restaurant Booking App
**Milestone:** M1 (due end of Week 2) — baseline + initial comprehension; *do not build a new system, do not break existing features*
**Date:** 2026-11-29
**Branch:** `m1-baseline` (from `5c8b338`); **no application code changed in MS1** — this commit only adds documentation/evidence.
**Submitted revision:** see `evidence/M1-git.txt`
**Evidence:** `docs/maintenance/evidence/` + repo `documentation/readme_images/` + user-supplied baseline screenshots
**Note on method:** this agent cannot view images natively. Screenshots referenced below were verified by **OCR text extraction** and cross-checked against the source code, Git history and a live smoke test; visual quality was not judged. Nothing was committed from screenshots; no secrets/tokens were read or stored.

---

## 1. System identification

| Item | Value (verified) |
|---|---|
| Name | **Restaurant Booking App** (Django table-booking app for a restaurant) |
| Type of task | **Legacy Software Maintenance** — maintain/improve an existing working system; *not* a new build |
| Original source | `https://github.com/Bear81/restaurant_booking` (public; default branch `main`; "Portfolio Project #4 - Django"); original author `Bear81` |
| Maintenance repository | `https://github.com/raniamohamedesawy/restaurant-booking-maintenance` (remote `origin`, branch `master`, pushed, tracking `origin/master`) |
| Origin of this copy | `restaurant_booking-main.zip` extracted to `C:\Projects\restaurant_booking-main\restaurant_booking-main` (project root = folder containing `manage.py`) |
| **Source / License** | **No `LICENSE` file in this repo; no license declared upstream.** GitHub reports `"license": null` for `Bear81/restaurant_booking`; `GET /repos/Bear81/restaurant_booking/license` → 404; GitHub "Create repository" shows **"Add license: No license"**. Documented explicitly; **no license is invented**. (Recommend confirming intent with the original author before redistribution.) |
| Technology stack | **Python 3.11** (local venv) / **Python 3.10.14** (`runtime.txt`, `python:3.10-slim` Docker) · **Django 4.2.15** · **Bootstrap 4.5.2** (CDN) · **SQLite** (dev) / **PostgreSQL** (production, `dj-database-url`, `psycopg2-binary` in Docker) · **django-allauth 64.1.0** · **Cloudinary + dj3-cloudinary-storage** · **Django Summernote** · **WhiteNoise** + `whitenoise.storage.CompressedManifestStaticFilesStorage` · **django-crispy-forms** · **gunicorn** · **Docker 29.5.2** (`Dockerfile` + `docker-compose.yml`) · `dj-database-url`, `dj3-cloudinary-storage`, `bleach`, `requests`, `six`, `sqlparse`, `tzdata` |
| Dependencies | `requirements.txt` (pinned; `psycopg2==2.9.9`, swapped to `psycopg2-binary` in Docker) + `requirements-dev.txt` (`psycopg2-binary`, `-r requirements.txt`); Docker `python:3.10-slim`, no `env.py` required |
| Key users / roles | **Customer** (guest reads public pages; registered user signs up/logs in, creates/edits/cancels **own** bookings, views own list/profile; cannot touch others' bookings — 404; cannot cancel/edit cancelled intentionally in original) · **Staff / Admin** (Django `/admin/`, `is_staff`/superuser; manages Booking/Table, menu `MenuPost`, `WebsiteImage`, `RestaurantInfo`, allauth users/email, Summernote; booking **confirmation/rejection + table allocation**; `createsuperuser`) · **Team** (see §6) |

### URL map (verified in `restaurant_booking/urls.py`, `bookings/urls.py`, `website/urls.py`)
`/` · `/menus/` · `/menus/<pk>/` · `/about-us/` · `/book-now/` · `/accounts/...` (allauth) · `/bookings/create/` · `/bookings/update/<pk>/` · `/bookings/cancel/<pk>/` · `/bookings/list/` · `/profile/` · `/admin/` · `/summernote/`. *(Smoke test results: `evidence/M1-smoke.txt`.)*

---

## 2. Install & run the **unmodified** system — evidence baseline works

Nothing was modified to obtain this evidence; verification was done on the untouched baseline (`m1-baseline`, app code identical to `5c8b338`), and smoke-tested on a **clean temporary copy** so the user's database was not touched.

### Setup steps (verified against `manage.py`, `settings.py`, `README.md`, `Dockerfile`, `docker-compose.yml`, and the project guide)
**Local (venv):**
1. Extract project; `cd restaurant_booking-main` (folder containing `manage.py`). Use **PowerShell** (not Git Bash/MSYS2); ignore `LF/CRLF` warnings.
2. `python -m venv .venv` then `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` (dev extras: `-r requirements-dev.txt`). (`psycopg2-binary` only needed for PostgreSQL; SQLite needs no build tools.)
3. **Do NOT** create `env.py`, and **do NOT** set `DATABASE_URL` for SQLite. Defaults: **`DEBUG=1`**, SQLite `db.sqlite3`. ⚠️ **`DATABASE_URL` is present → `ssl_require=True` → `sslmode` is added; with SQLite this breaks** (`TypeError: 'sslmode' is an invalid keyword argument`; reproduced; the project guide §8 documents the same). Set `DATABASE_URL` **only** for PostgreSQL.
4. `python manage.py migrate`
5. `python manage.py runserver` → `http://127.0.0.1:8000` (not `0.0.0.0`)
6. `python manage.py collectstatic --noinput` (needed because `CompressedManifestStaticFilesStorage`; `staticfiles/` is gitignored and generated)
7. `python manage.py createsuperuser` → `/admin/`
8. `python manage.py test`
**Docker:** `docker compose up --build` (Docker Desktop running; port `8000:8000`; busy port → `8001:8000`; open `http://localhost:8000`; ignore `Gordon agent is not responding` / pip-root warnings); `docker compose exec web python manage.py createsuperuser`; `docker compose down`. Production env: `SECRET_KEY`, `DATABASE_URL`, `DEBUG=0`, `ALLOWED_HOSTS`, `CLOUDINARY_*`.

### Baseline evidence (verified)
- **Live smoke test** (clean temp copy, anonymous): `200 /`, `/menus/`, `/about-us/`, `/book-now/`, `/accounts/login/`, `/accounts/signup/`; **`302`** `/admin/`, `/profile/`, `/bookings/list/`, `/bookings/create/` → login; **`404`** unknown. `evidence/M1-smoke.txt`.
- **Automated test baseline** (`python manage.py test`, Django `System check ... no issues`): **13 tests**, **`Python 3.11` local: 12 pass + 1 FAIL** (`bookings.tests.test_forms.TestBookingForm.test_form_missing_required_fields`). `evidence/M1-tests-local.txt`. A `RuntimeWarning: naive datetime` is emitted by one test.
- **Docker/Python 3.10 baseline** (from captured output + code): **13 tests, `FAILED (failures=1, errors=2)`** — same broken test + `ValueError: Missing staticfiles manifest entry for 'website/images/apple-touch-icon.png'` (no `/app/staticfiles/`, `collectstatic` not run in `Dockerfile`, `staticfiles/` gitignored); `UserWarning: No directory at: /app/staticfiles/`. *Matches* the project guide's documented "original test suite: 13 tests, 3 failing (1 failure + 2 errors)" and its `collectstatic` advice. **Environment-dependent; recorded, not hidden.**
- **Unmodified-system workflow** (recorded from baseline screenshots + reproducible above): signup → login → create booking → edit booking → cancel booking; logout; admin; menu; home. **Superuser created successfully**; **master pushed; `v0-baseline` pushed**; commit history `7f36414 Baseline…` + `5c8b338 Setup: add Docker…`.
- **Git**: `v0-baseline` → `7f36414eebb46180fc2410e3bceb45453f6420d6`; `HEAD 5c8b338…`; remote as above. `evidence/M1-git.txt`.

### Baseline screenshots (evidence index — nothing copied/committed; no secrets)
Required MS1 screenshots are satisfied by **user-supplied screenshots** + repo `documentation/readme_images/` + saved text evidence. Reference set: home (logged-out/logged-in), `Our Menus`, Featured Dishes + testimonials + footer, login, signup, logout-confirmation, create booking, my bookings, edit booking, cancelled, `/book-now/`, `/admin/` + bookings/tables/menu/website-image/restaurant-info + add forms + `createsuperuser`, `git`/`docker`/push output, test output. **Still recommended before final MS1 submission:** add responsive (mobile/tablet/desktop) screenshots and logged-out (Incognito) variants, and place chosen images under `docs/maintenance/evidence/screenshots/` (none added automatically).

---

## 3. Feature inventory (from actual code; nothing removed)

**Public (no login):** home `/`; menus list `/menus/`; menu detail `/menus/<pk>/`; about `/about-us/`; contact/book-now `/book-now/`; static/media. **Auth (allauth):** signup/login/logout `/accounts/…`, password reset; **email verification**; styled templates. **Customer (`@login_required`, own records only):** create booking `/bookings/create/`; edit `/bookings/update/<pk>/` (resets status→pending); cancel `/bookings/cancel/<pk>/` (status→cancelled; currently **GET**); list `/bookings/list/` + `/profile/`. **BookingForm:** `number_of_guests`, `special_requests`, `booking_date`, `booking_time` (12:00–22:00 /30min); builds `booking_datetime`; timezone-aware; rejects past; **no capacity/max checks**. **Admin:** Django admin for `Booking`, `Table`, `MenuPost`, `WebsiteImage`, `RestaurantInfo`, `User`, allauth, `Summernote`; booking list search/filter/status; table assignment; confirmation/rejection. **Content:** `RestaurantInfo`, `WebsiteImage`, `MenuPost` (Summernote); **Cloudinary** media; **WhiteNoise** static.

## 4. Architecture / data flow (verified)

```mermaid
flowchart LR
  Browser["Browser (anonymous / authenticated / staff)"]
  Browser --> URLs["restaurant_booking.urls"]
  URLs --> ACCT["django-allauth (/accounts)"]
  URLs --> ADMIN["Django admin (/admin)"]
  URLs --> W["website.views"]
  URLs --> B["bookings.views"]
  W --> WM["website.models: MenuPost, WebsiteImage, RestaurantInfo"]
  B --> BF["website.forms.BookingForm"]
  BF --> BM["bookings.models: Booking, Table"]
  WM --> DB[("SQLite (dev) / PostgreSQL (prod)")]
  BM --> DB
  ACCT --> DB
  ADMIN --> DB
  W --> STATIC["WhiteNoise static + Cloudinary media"]
  WM --> STATIC
  SUM["django-summernote"] --> WM
  SUM --> ADMIN
```

**Code modules:** `bookings` (Booking/Table models, `create_booking`/`update_booking`/`cancel_booking`/`booking_list`, urls, admin, tests, migrations `0001..0003`) · `website` (`home`/`menus`/`menu_list`/`menu_detail`/`about_us`/`contact_us`, `BookingForm`, `MenuPost`/`WebsiteImage`/`RestaurantInfo`, urls, admin, tests, migrations `0001..0005`; *note a dead `menus` view pointing to a missing `website/menus.html`; `contact_us` POST is a no-op `pass`*) · `restaurant_booking` (settings, root urls, wsgi/asgi) · `templates` (allauth/admin/base) · `static` → `staticfiles` (gitignored) · `migrations`.

**Database entities (SQLite/PostgreSQL):**
| Entity | Key fields / relations |
|---|---|
| `auth_user` (+allauth `EmailAddress`, `SocialAccount`, `Group`, …) | id, username, email, password(hash), is_staff, is_superuser, is_active |
| `bookings_booking` | user FK→User (CASCADE, `related_name=bookings`); **`table` OneToOne→Table** (null/blank; **not populated by `create_booking`**); `booking_datetime` DateTime; `number_of_guests` PositiveInteger (**allows 0**); `status` (pending/confirmed/rejected/cancelled); `special_requests`. *No created_at/updated_at.* |
| `bookings_table` | `table_number` unique; `capacity` PositiveInteger |
| `website_menupost` | title, blurb, Summernote content, `image` FK→WebsiteImage (SET_NULL, null), created_at, updated_at |
| `website_websiteimage` | name, `category` (8 choices), `image_url` URL(500) |
| `website_restaurantinfo` | name, address, contact_details, opening_hours, description, about_us |

---

## 5. Known baseline issues (recorded, **not fixed in MS1**; full log + triage in MS2, fixes in MS3+)
See `MAINTENANCE_LOG.md`. Summary of baseline facts: broken `test_form_missing_required_fields`; naive-datetime test; Docker `collectstatic`/`staticfiles` gap; `number_of_guests` 0/large + no capacity; no double-booking protection; `table` OneToOne + never assigned; no max booking date; **cancel via GET (no CSRF)**; edit cancelled→pending + cancelled actions still shown; `print()` debug in `about_us`; `contact_us` no-op + no form; `/book-now/`; dead `menus` view; no `LICENSE`; empty DB (0 tables/0 menu/0 restaurant-info/0 website-images); `DATABASE_URL`+sqlite `sslmode` pitfall. **Existing features preserved; nothing broken.**

## 6. Team role allocation + contribution plan — **solo contributor**
**No team.** Single contributor **Rania Mohamed Esawy** (`@raniamohamedesawy`, repo owner; repo Git identity `Rania Mohamed Esawy <raniamohamedesawy@gmail.com>`), carrying **all roles**: corrective maintenance + bug reproduction/fixes + tests; adaptive + perfective maintenance + UI/responsive + measurements; waiting-list domain + table/booking model + capacity analysis (MS5 prep) + impact analysis; testing + documentation + maintenance log + screenshots + Git hygiene + report. **Contribution plan (solo):** regular attributable commits; `[M<n>][DEF-xx] …`; separate **setup** vs **fix** commits; branch per milestone; tag per submission; honest per-milestone summary.
**AI-assisted:** documentation/commits are generated with an AI coding agent **under maintainer direction**; the maintainer remains the sole **contributor/author of record**; nothing is claimed as done without verification (see commit message + evidence).
**Note vs guide:** the student guide describes a **group of 4 with all four identifiable contributions**; working **solo** cannot independently satisfy that requirement — user to confirm any solo waiver with the instructor. (User has **confirmed with the professor** that the system is **restaurant booking**, not course registration, and that the mapping is accepted — §1/§2.)
*(This MS1 commit is documentation-only; see `MAINTENANCE_LOG.md` owner field.)*

## 7. Git / submission hygiene (MS1)
- Baseline preserved: `7f36414`, tag `v0-baseline`, **not rewritten/re-tagged**; Docker commit `5c8b338`; separate setup vs feature commits; **`staticfiles/`, `db.sqlite3`, `media`, venv gitignored**; no secrets committed. Pushed `master`. 
- **Do not commit** the user's pre-existing uncommitted change: `TESTING (1).md` is deleted in the working tree (unrelated to this milestone) — left untouched.
- This milestone adds only `docs/maintenance/**`; **no application code changed**.
- Submission: progress summary + this evidence + link to repo at submitted revision + tag (`m1` suggested for the group; not created/pushed automatically).

## 8. MS1 deliverables checklist
- [x] system identified + source + **license finding** + stack + setup + key users
- [x] unmodified system runs; baseline evidence (smoke + tests local & Docker) + known issues
- [x] feature inventory + architecture/data-flow diagram
- [x] modules + DB entities + dependencies
- [x] Git baseline `v0-baseline` + Docker + pushed; nothing broken
- [x] role allocation + contribution plan — **solo contributor (Rania Mohamed Esawy)**; note guide says group of 4
- [x] 2–4-page-equivalent overview (this document) + setup + evidence index
- [ ] add chosen **screenshots** (incl. responsive) into `evidence/screenshots/`
- [x] contributor identified — **solo (Rania Mohamed Esawy)**; no team; individual contribution = sole contributor (+AI-assisted)
- [x] confirm **restaurant-not-course-registration** mapping with instructor — **confirmed with professor**
- [ ] **original-author license intent** with original author — no license declared (verified); intent to redistribute **not** separately confirmed
- [ ] confirm **solo vs group-of-4** requirement with instructor
- [ ] (optional) fix baseline reproducible setup issue `DEF-13` (Docker `collectstatic`) — *scheduled MS3, not done in MS1*
