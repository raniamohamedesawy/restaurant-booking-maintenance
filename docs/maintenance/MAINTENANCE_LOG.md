# Maintenance Request Log

Canonical log for Software Maintenance — Restaurant Booking App. One row per request. **Nothing here is a claim that work is done; `status` reflects reality.** Full triage/impact analysis begins in **MS2**; defect fixes are committed in traceable increments linked to `ID` (e.g. `[M3][DEF-02] …`).

## Schema
`ID | description | evidence | category | severity/priority | owner | status | module/file | repro steps | expected vs actual | linked commits`

- **category:** corrective · adaptive · perfective · preventive
- **severity/priority:** high · medium · low
- **status:** candidate → triaged → in-progress → fixed/verified → closed (or `wontfix`/`deferred`, documented)
- **owner:** **solo contributor Rania Mohamed Esawy** (no team); see `M1-baseline.md` §6.

## Template row
| ID | description | evidence | category | severity | owner | status | module/file | repro | expected vs actual | commits |
|---|---|---|---|---|---|---|---|---|---|---|

---

## Baseline records (MS1) — candidates found while establishing baseline; **triage in MS2**, fixes not in MS1
| ID | description | evidence | category | severity | owner | status | module/file |
|---|---|---|---|---|---|---|---|
| DEF-01 | Broken test `test_form_missing_required_fields`: asserts `user`/`booking_datetime` keys that `BookingForm` never produces | `evidence/M1-tests-local.txt`; `bookings/tests/test_forms.py` | corrective (test defect) | high | Rania Mohamed Esawy | **fixed / verified** `[M3][DEF-01]` | `bookings/tests/test_forms.py`, `website/forms.py` |
| DEF-02 | `number_of_guests` accepts **0** / very large values; no min; no `Table.capacity` check | code; guide; baseline | corrective | high | Rania Mohamed Esawy | **fixed / verified (≥1 guest; MinValueValidator + form clean + CHECK `booking_guests_min_1` + migration 0004) `[M3][DEF-02]`**; capacity/double-booking = DEF-06/07 (MS5) | `bookings/models.py`, `website/forms.py`, `bookings/migrations`, `bookings/views.py` |
| DEF-03 | `cancel_booking` triggered by **GET** without CSRF (side effect; any logged-in GET cancels) | `bookings/urls.py`, `bookings/views.py`, `booking_list.html`; guide | corrective (security) | high | Rania Mohamed Esawy | **fixed / verified (POST+CSRF; GET no-cancel; confirmation; `@login_required`+own-only kept) `[M3][DEF-03]`** | `bookings/views.py`, `bookings/templates/bookings/booking_list.html`, `bookings/templates/bookings/booking_cancel_confirm.html` |
| DEF-04 | No upper bound on booking date (e.g. year 2099 accepted) | code; guide | corrective | medium | Rania Mohamed Esawy | verified reproduced (`2099` VALID; past rejected; `evidence/M2-exploratory-verification.txt`) | `website/forms.py` |
| DEF-05 | Editing a **cancelled** booking resets status→`pending`; cancelled still shows Edit/Cancel | `bookings/views.py`; baseline screenshots | corrective | medium | Rania Mohamed Esawy | verified (`status='pending'` unconditional + screenshot cancelled + `Cancel` shown) | `bookings/views.py`, `booking_list.html` |
| DEF-06 | No double-booking / capacity protection (same table+time accepted; capacity ignored) | code; guide | corrective | high | Rania Mohamed Esawy | triaged | `bookings/models.py`, `bookings/views.py` |
| DEF-07 | `Booking.table` **OneToOne** (a table once ever) **and never assigned** in `create_booking` → `N/A`, no capacity/waiting-list foundation | `bookings/models.py`, `bookings/views.py`; screenshots | corrective + design | high | Rania Mohamed Esawy | triaged | `bookings/models.py`, `bookings/views.py`, migrations |
| DEF-08 | `print()` debugging left in `about_us` | `website/views.py`; guide | preventive | low | Rania Mohamed Esawy | triaged | `website/views.py` |
| DEF-09 | `contact_us` POST is no-op `pass`; no contact form in template; `/book-now/` | `website/views.py`, `contact_us.html`; screenshot | corrective | low | Rania Mohamed Esawy | triaged | `website/views.py`, `website/templates/website/contact_us.html` |
| DEF-10 | Dead `website.views.menus` referencing missing `website/menus.html`; not routed | `website/views.py`, templates | preventive | low | Rania Mohamed Esawy | triaged | `website/views.py` |
| DEF-11 | `RuntimeWarning: naive datetime` from test; `USE_TZ=True` | test output | preventive | low | Rania Mohamed Esawy | triaged | `bookings/tests/…`, `website/forms.py` |
| DEF-12 | **No `LICENSE`** in repo; upstream `license: null` | `M1-baseline.md`; GitHub API; screenshot | (MS1 / legal) | — | Rania Mohamed Esawy | documented | repo root |
| DEF-13 | Docker `python:3.10-slim` does **not** run `collectstatic`; `staticfiles/` gitignored → `Missing staticfiles manifest … apple-touch-icon.png`, 2 profile errors in container | `evidence/…`; `Dockerfile`, `.gitignore`, `settings.py`; screenshots | corrective (setup/operational) | high | Rania Mohamed Esawy | **defect verified** (screenshots + code; repro `docker compose exec web python manage.py test`; `failures=1, errors=2`); **fix applied** `RUN python manage.py collectstatic --noinput` in `Dockerfile` `[M3][DEF-13]`; **verified in Docker (2026-11-30): image build succeeded; `python manage.py test` Ran 19 tests, OK (`evidence/M3-after-docker-tests.txt`); clean-clone build not verified** | `Dockerfile`, `.dockerignore`, `restaurant_booking/settings.py`, `.gitignore` |
| DEF-14 | `DATABASE_URL=sqlite://…` + `ssl_require=bool(DATABASE_URL)` → `sslmode` breaks SQLite (`TypeError`); guide says don't set `DATABASE_URL` | reproduced; `settings.py`; guide §8 | (setup, not app bug) | — | Rania Mohamed Esawy | documented | `restaurant_booking/settings.py`, docs |
| DEF-15 | Cancelled booking still shows Cancel/Edit; re-cancel possible | `booking_list.html`; screenshot | perfective/corrective | low | Rania Mohamed Esawy | triaged | `bookings/templates/bookings/booking_list.html`, `bookings/views.py` |
| **DEF-16** | **Waiting List request:** join waiting list when **no table available** (capacity + datetime); prevent duplicate; FIFO + first-eligible ordering; seat-freed transfer; status updates; validation + access control; `WaitingList(user, booking_datetime/date+time, number_of_guests, created_at, status)`; **depends DEF-06/DEF-07**; AC in `M2-waiting-list-acceptance.md` | guide (waiting-list); restaurant "no available table" (`N/A`, `0 tables`, no capacity check); MS2 | **adaptive (new feature)** | high | Rania Mohamed Esawy | **triaged; acceptance criteria defined (MS2); implementation scheduled MS5** | `bookings.models`, `bookings.views`, `bookings.urls`, `bookings.templates`, `bookings.admin`, migrations |

> **Adaptive** (MS4-prep, candidate): Bootstrap **4.5.2→5.x**; **Python 3.10→3.11/3.12** (3.10 EOL); Django **4.2→5.x LTS** (4.2 EOL); responsive hardening. **Perfective** (MS4-prep, candidate): booking **search/filter** + **clearer status/cancel messaging** + hide actions on cancelled + empty-state; contrast; measured performance. **Preventive** (MS5-prep): consolidate duplicated create/update validation; split view responsibilities; add tests. **Waiting List** request recorded as **DEF-16** (see `M2-waiting-list-acceptance.md`); implementation scheduled MS5. 
> Baseline known issues are **not** asserted fixed; evidence + honest status only.
