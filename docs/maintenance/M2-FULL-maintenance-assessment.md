# Milestone 2 — Maintenance Assessment and Planning — COMPLETE PACKAGE

**Project:** Software Maintenance — Restaurant Booking App · **Solo contributor:** Rania Mohamed Esawy · **System:** restaurant booking (confirmed with professor; not course registration) · **Date:** 2026-11-30 · **Branch:** `m2-assessment` · **No application code changed in MS2.** · AI-assisted, **evidence-verified**, nothing claimed fixed.

This single file contains **everything required for Milestone 2**. Full detail is also kept in separate sources (`MAINTENANCE_LOG.md`, `M2-impact-analysis.md`, `M2-work-plan.md`, `M2-test-cases.md`, `M2-waiting-list-acceptance.md`, `evidence/M2-exploratory-verification.txt`); this document is the **complete consolidated package**. Canonical live log remains `MAINTENANCE_LOG.md` (snapshot included below).

---

## Milestone 2 requirements (verbatim from the student guide)

### Required work
- **Inspect code and run exploratory tests** to find defects, **code smells**, **usability** and **compatibility** issues.
- **Create a maintenance request log** with **ID, description, evidence, category, severity/priority, owner and status.**
- Identify **at least three genuine defects** for corrective maintenance **and tasks covering adaptive, perfective and preventive maintenance.**
- **Perform impact analysis** for proposed changes, including **affected modules, data, interfaces, risks and tests.**
- **Prepare a feasible plan for Weeks 5–12** and **define acceptance criteria for the waiting-list feature.**

### What to submit
- **Issue inventory and maintenance request log** (**at least six entries including waiting-list request**).
- **Impact analysis matrix and prioritized work plan.**
- **Initial test cases and acceptance criteria.**

## Milestone 2 requirements — status

### Required work
| # | Requirement | Status | Where in this file / evidence |
|---|---|---|---|
| 1 | **Inspect code and run exploratory tests** to find defects, **code smells**, **usability** and **compatibility** issues. | **Done** | `M2-maintenance-assessment.md`; this file §"Inspection & exploratory testing"; `evidence/M2-exploratory-verification.txt`; code + screenshots + `manage.py test`. |
| 2 | **Create a maintenance request log** with **ID, description, evidence, category, severity/priority, owner, status.** | **Done** | `MAINTENANCE_LOG.md` (canonical); full snapshot in §"Maintenance Request Log". |
| 3 | **Identify ≥3 genuine defects** for corrective maintenance **and tasks covering adaptive, perfective and preventive maintenance.** | **Done** | **16 entries**; **corrective DEF-01/02/03/04/05/06/07/09/13 + DEF-01..15**; **adaptive DEF-16 + MS4 Bootstrap/runtime + DEF-07**; **perfective DEF-05/15 + MS4 + contact**; **preventive DEF-08/10/11 + shared-validation**; see table. |
| 4 | **Perform impact analysis** for proposed changes, including **affected modules, data, interfaces, risks and tests.** | **Done** | `M2-impact-analysis.md`; §"Impact Analysis Matrix". |
| 5 | **Prepare a feasible plan for Weeks 5–12** **and define acceptance criteria for the waiting-list feature.** | **Done** | `M2-work-plan.md`; §"Weeks 5–12"; `M2-waiting-list-acceptance.md`; §"Waiting List acceptance criteria". |

### What to submit
| # | Submission | Status | Where |
|---|---|---|---|
| 1 | **Issue inventory and maintenance request log** (**≥6 entries incl. waiting-list request**). | **Done — 16 entries incl. DEF-16 waiting-list.** | §"Maintenance Request Log". |
| 2 | **Impact analysis matrix and prioritized work plan.** | **Done.** | §"Impact Analysis Matrix" + §"Prioritized plan + Weeks 5–12". |
| 3 | **Initial test cases and acceptance criteria.** | **Done.** | `M2-test-cases.md`; §"Initial test cases"; §"Waiting List acceptance criteria". |

### General rules honored
Same Git repo; regular commits; `[M2]…` + `[DEF-xx]` links; **system stays operational; nothing broken; no app code in MS2**; **no scope change without doc**; **known unresolved defects documented**; **no secrets**; `TESTING (1).md` (user's uncommitted deletion) **not touched**; **not** `git add .`; evidence + revision; **honest verification + limits** (cannot view images natively; OCR used; `verified reproduced` only where actually shown; `scheduled MS3/MS5` not claimed done).

---

## Inspection & exploratory testing (what was actually checked)
- **Code:** `bookings.models` (`Booking`, `Table`, `status`, `PositiveIntegerField`, `OneToOne`, `capacity`), `bookings.views` (`create_booking`, `update_booking`, `cancel_booking`, `booking_list`), `bookings.urls`, `bookings.admin`, `website.views`, `website.forms.BookingForm` (`clean`, `booking_time` choices, `make_aware`, `must-be-in-future`, no min/max/capacity), `website.models`, `website.admin`, `restaurant_booking.settings` (`USE_TZ`, `DEBUG`, `STATICFILES_STORAGE`, `DATABASE_URL`/`ssl_require`, `dj_database_url`), root urls, `Dockerfile`, `.dockerignore`, `.gitignore`, `requirements`, `migrations`, `templates`. 
- **Automated suite:** `python manage.py test` → **13 tests; local Python 3.11 = 12 + 1 FAIL; Docker Python 3.10 = `failures=1, errors=2`.** 
- **Exploratory verification (no DB mutation, no app change; `evidence/M2-exploratory-verification.txt`):** `BookingForm` `number_of_guests` 2/0/9999/**-1**; `booking_date` future/2099/past; `booking_time` choice; **DEF-02 `guests=0` & `9999` VALID**; **DEF-04 `2099` VALID**; past rejected; no `Table.capacity` check. 
- **Cross-checked** user baseline screenshots (OCR; cannot view images natively) + `M1-baseline.md`. 
- **Code smells / usability / compatibility** recorded as **DEF-08/09/10/11/14/15** + preventive + adaptive notes; **non-defects** noted (booking-time choices; must-be-future; own-only 404; `@login_required`; CSRF on POST; empty `WebsiteImage`/`MenuPost`/`Tables`; no `print` in production path beyond DEF-08; `contact_us` renders). 
- **Honest limits:** DEF-03 confirmed by code + `Cancel` GET link + screenshot, **not** a live CSRF attack; DEF-05 by `status='pending'` + screenshot; DEF-13 by screenshots + code (repro command documented, **not re-run vs Docker in this pass**); nothing claimed fixed.

---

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
| DEF-01 | Broken test `test_form_missing_required_fields`: asserts `user`/`booking_datetime` keys that `BookingForm` never produces | `evidence/M1-tests-local.txt`; `bookings/tests/test_forms.py` | corrective (test defect) | medium | Rania Mohamed Esawy | verified reproduced (`manage.py test`) | `bookings/tests/test_forms.py`, `website/forms.py` |
| DEF-02 | `number_of_guests` accepts **0** / very large values; no min; no `Table.capacity` check | code; guide; baseline | corrective | high | Rania Mohamed Esawy | verified reproduced (`guests=0` & `9999` VALID; no capacity; `evidence/M2-exploratory-verification.txt`) | `bookings/models.py`, `website/forms.py`, `bookings/views.py` |
| DEF-03 | `cancel_booking` triggered by **GET** without CSRF (side effect; any logged-in GET cancels) | `bookings/urls.py`, `bookings/views.py`, `booking_list.html`; guide | corrective (security) | high | Rania Mohamed Esawy | verified (no POST/CSRF check + GET `Cancel` link + screenshot; code) | `bookings/views.py`, `bookings/urls.py`, `bookings/templates/bookings/booking_list.html` |
| DEF-04 | No upper bound on booking date (e.g. year 2099 accepted) | code; guide | corrective | medium | Rania Mohamed Esawy | verified reproduced (`2099` VALID; past rejected; `evidence/M2-exploratory-verification.txt`) | `website/forms.py` |
| DEF-05 | Editing a **cancelled** booking resets status→`pending`; cancelled still shows Edit/Cancel | `bookings/views.py`; baseline screenshots | corrective | medium | Rania Mohamed Esawy | verified (`status='pending'` unconditional + screenshot cancelled + `Cancel` shown) | `bookings/views.py`, `booking_list.html` |
| DEF-06 | No double-booking / capacity protection (same table+time accepted; capacity ignored) | code; guide | corrective | high | Rania Mohamed Esawy | triaged | `bookings/models.py`, `bookings/views.py` |
| DEF-07 | `Booking.table` **OneToOne** (a table once ever) **and never assigned** in `create_booking` → `N/A`, no capacity/waiting-list foundation | `bookings/models.py`, `bookings/views.py`; screenshots | corrective + design | high | Rania Mohamed Esawy | triaged | `bookings/models.py`, `bookings/views.py`, migrations |
| DEF-08 | `print()` debugging left in `about_us` | `website/views.py`; guide | preventive | low | Rania Mohamed Esawy | triaged | `website/views.py` |
| DEF-09 | `contact_us` POST is no-op `pass`; no contact form in template; `/book-now/` | `website/views.py`, `contact_us.html`; screenshot | corrective | low | Rania Mohamed Esawy | triaged | `website/views.py`, `website/templates/website/contact_us.html` |
| DEF-10 | Dead `website.views.menus` referencing missing `website/menus.html`; not routed | `website/views.py`, templates | preventive | low | Rania Mohamed Esawy | triaged | `website/views.py` |
| DEF-11 | `RuntimeWarning: naive datetime` from test; `USE_TZ=True` | test output | preventive | low | Rania Mohamed Esawy | triaged | `bookings/tests/…`, `website/forms.py` |
| DEF-12 | **No `LICENSE`** in repo; upstream `license: null` | `M1-baseline.md`; GitHub API; screenshot | (MS1 / legal) | — | Rania Mohamed Esawy | documented | repo root |
| DEF-13 | Docker `python:3.10-slim` does **not** run `collectstatic`; `staticfiles/` gitignored → `Missing staticfiles manifest … apple-touch-icon.png`, 2 profile errors in container | `evidence/…`; `Dockerfile`, `.gitignore`, `settings.py`; screenshots | corrective (setup/operational) | high | Rania Mohamed Esawy | verified (screenshots + code; repro `docker compose exec web python manage.py test`; `failures=1, errors=2`) | `Dockerfile`, `.dockerignore`, `restaurant_booking/settings.py`, `.gitignore` |
| DEF-14 | `DATABASE_URL=sqlite://…` + `ssl_require=bool(DATABASE_URL)` → `sslmode` breaks SQLite (`TypeError`); guide says don't set `DATABASE_URL` | reproduced; `settings.py`; guide §8 | (setup, not app bug) | — | Rania Mohamed Esawy | documented | `restaurant_booking/settings.py`, docs |
| DEF-15 | Cancelled booking still shows Cancel/Edit; re-cancel possible | `booking_list.html`; screenshot | perfective/corrective | low | Rania Mohamed Esawy | triaged | `bookings/templates/bookings/booking_list.html`, `bookings/views.py` |
| **DEF-16** | **Waiting List request:** join waiting list when **no table available** (capacity + datetime); prevent duplicate; FIFO + first-eligible ordering; seat-freed transfer; status updates; validation + access control; `WaitingList(user, booking_datetime/date+time, number_of_guests, created_at, status)`; **depends DEF-06/DEF-07**; AC in `M2-waiting-list-acceptance.md` | guide (waiting-list); restaurant "no available table" (`N/A`, `0 tables`, no capacity check); MS2 | **adaptive (new feature)** | high | Rania Mohamed Esawy | **triaged; acceptance criteria defined (MS2); implementation scheduled MS5** | `bookings.models`, `bookings.views`, `bookings.urls`, `bookings.templates`, `bookings.admin`, migrations |

> **Adaptive** (MS4-prep, candidate): Bootstrap **4.5.2→5.x**; **Python 3.10→3.11/3.12** (3.10 EOL); Django **4.2→5.x LTS** (4.2 EOL); responsive hardening. **Perfective** (MS4-prep, candidate): booking **search/filter** + **clearer status/cancel messaging** + hide actions on cancelled + empty-state; contrast; measured performance. **Preventive** (MS5-prep): consolidate duplicated create/update validation; split view responsibilities; add tests. **Waiting List** request recorded as **DEF-16** (see `M2-waiting-list-acceptance.md`); implementation scheduled MS5. 
> Baseline known issues are **not** asserted fixed; evidence + honest status only.


---

# Milestone 2 — Maintenance Assessment and Planning

**Project:** Software Maintenance — Restaurant Booking App
**Milestone:** M2 (due end of Week 4) — *identify, classify, prioritize real maintenance work; system stays operational; no app code changed in MS2*
**Date:** 2026-11-29 · **Branch:** `m2-assessment` · **Builds on:** MS1 (`m1-baseline`, `M1-baseline.md`)
**Solo contributor:** Rania Mohamed Esawy · **System:** restaurant booking (confirmed with professor) · AI-assisted, evidence-verified.

## Goal
Turn the MS1 baseline into a **real, evidence-backed problem inventory**: inspect code, run exploratory tests, find defects / code smells / usability / compatibility issues; classify + prioritize; **impact analysis**; a **feasible plan for Weeks 5–12**; **acceptance criteria for Waiting List**; **initial test cases**.

## Method (what was actually done — honest)
- **Code inspection** of `bookings`, `website`, `restaurant_booking`, `website/forms.BookingForm`, templates, `admin`, URLs, `Dockerfile`, `settings.py`, `.gitignore`, `requirements`, `migrations`. 
- **Ran the existing suite:** `python manage.py test` → **13 tests; local Python 3.11 = 12 + 1 FAIL; Docker Python 3.10 = 13 / failures=1 errors=2** (MS1 evidence + user screenshots). 
- **Exploratory verification** (no DB mutation; no app change): standalone checks against `BookingForm`. **Evidence `evidence/M2-exploratory-verification.txt`.** 
- Cross-checked against **user-provided baseline screenshots** (OCR; cannot view images natively) + project guide + `M1` log.

## Exploratory verification results (this session)
| Defect | Check | Result |
|---|---|---|
| DEF-01 | `python manage.py test bookings.tests.test_forms` | **FAIL** `'user' not found in {...}` (test defect) |
| DEF-02 | `number_of_guests`=2 / **0** / **9999** / -1 | 2 valid · **0 VALID** · **9999 VALID** · -1 invalid (`>=0`); **no capacity check** |
| DEF-04 | `booking_date` future / **2099** / past 2020 | future valid · **2099 VALID** · past **invalid** "Booking must be in the future." |
| DEF-03 | `GET /bookings/cancel/<pk>/` | view cancels on **GET**; **no `request.method=='POST'`/CSRF check** (code + `Cancel` link + screenshot) |
| DEF-05 | edit `cancelled` booking | `update_booking` sets **`status='pending'` unconditionally**; cancelled still shows Edit/Cancel (screenshot) |
| DEF-13 | Docker test | **failures=1 errors=2** `Missing staticfiles manifest … apple-touch-icon.png`; `Dockerfile` no `collectstatic`; `staticfiles/` gitignored (screenshots + code); repro command documented |
| DEF-06/07 | code | no double-booking; no `Table.capacity` check; `table` **OneToOne** + **never assigned** in `create_booking` → `N/A`; no waiting list |
| — | `booking_time` | **ChoiceField** restricted to **12:00–22:00 / 30 min**; past-time rejected; **`00:30` invalid choice**. Not a defect. |

**Honest limits:** model can't view images (OCR used); DEF-03/05 confirmed by **code + screenshots**, not by a full live CSRF attack; DEF-13 confirmed by **screenshots + code**, repro command documented, not re-run against Docker in this session; `print()`/dead view/etc. read in code. **Nothing claimed fixed.**

## Inventory summary
See **`MAINTENANCE_LOG.md`** (canonical). Counts: **16 maintenance requests** (`DEF-01…DEF-15` + `DEF-16` waiting-list). **≥3 genuine corrective** + **adaptive** + **perfective** + **preventive** + **waiting-list request** all present. Non-defects noted (booking-time choices; `must-be-in-future`; `Prevent past booking`; `404`/`access control` positive; `login_required`; `CSRF` on POST; `Prevent duplicate`... where actually true). **Known baseline defects are recorded, not fixed in MS2.**

## Outputs (this milestone)
- `MAINTENANCE_LOG.md` — triaged log (**≥6; incl. waiting-list DEF-16**). 
- `M2-impact-analysis.md` — **impact analysis matrix**. 
- `M2-work-plan.md` — **prioritized plan Weeks 5–12**. 
- `M2-test-cases.md` — **initial test cases + acceptance**. 
- `M2-waiting-list-acceptance.md` — **Waiting List acceptance criteria**. 
- `evidence/M2-exploratory-verification.txt`.


---

# Milestone 2 — Impact Analysis Matrix

For each proposed change: **affected modules, data, interfaces, risks, tests**. MS2 planning only; **nothing implemented in MS2**. `module = bookings / website / restaurant_booking / templates / Docker`. (`bookings.views`, `website.forms.BookingForm`, etc.)

| ID / change | Category | Affected **modules** | Affected **data** | Affected **interfaces** | **Risks** | **Tests** |
|---|---|---|---|---|---|---|
| DEF-01 fix broken `test_form_missing_required_fields` | corrective | `bookings.tests` | none | none (test-only) | test asserts nonexistent keys; trivial | corrected assertions + full `manage.py test` green |
| DEF-02 `number_of_guests ≥ 1` + capacity | corrective | `bookings.models`, `website.forms`, `bookings.views` | `Booking.number_of_guests`, `Table.capacity`; **migration** `MinValueValidator(1)`; possible existing 0 rows | form error + model validation; **no URL change** | DB rows with 0; capacity check ties to `table` (DEF-07); interaction w/ waiting list; back-compat | `BookingForm` 0→invalid, huge→policy, 1→ok; `MinValueValidator`; existing bookings; no break to login/cancel |
| DEF-03 cancel via **POST + CSRF** | corrective (security) | `bookings.views`, `bookings.urls`, `bookings.templates` | none | **GET no longer cancels**; **POST + `{% csrf_token %}`**; confirmation page; still own-only + `@login_required` | existing links/bookmarks; tests relying on GET; CSRF cookie | GET no-cancel; POST cancel; **CSRF required**; non-owner 404; not-logged-in 302; regression booking list |
| DEF-04 upper bound on date | corrective | `website.forms` | none | form error for far-future; horizon config; **no URL change** | horizon policy choice; `booking_time` choices unaffected; tz-aware | 2099→invalid; edge horizon; past still invalid; `booking_time` choices intact |
| DEF-05 don't reset cancelled→pending | corrective | `bookings.views`, `bookings.templates` | `Booking.status` | preserve `cancelled`; optionally block edit on cancelled; hide Edit/Cancel (DEF-15) | status transitions; edit-then-cancel interplay; confirmed/rejected semantics | edit cancelled stays cancelled; edit pending→pending; login/cancel regression; no break |
| DEF-06 no double-booking / capacity | corrective | `bookings.models`, `bookings.views`, `bookings.forms?` | `Booking`, `Table`, migration; concurrency | reject conflicting table/time; **transaction/`select_for_update`** | race conditions; currently `table` never set; interacts DEF-07 + waiting list (DEF-16); capacity | double-book rejected; capacity; **concurrency**; empty table list; no break |
| DEF-07 `table` OneToOne→**FK** + assign + capacity | corrective + design | `bookings.models`, `bookings.views`, migrations | `Booking.table` **OneToOne→ForeignKey(null)**; migration; data backfill | admin; capacity; **waiting-list foundation** | **schema migration**; existing nulls; table lifecycle; MS5 dependency | `table` assigned; multiple bookings share table across **different** times; capacity; migration reversible-ish; no break |
| DEF-13 Docker `collectstatic` | corrective (setup/operational) | `Dockerfile`, `.dockerignore`, `restaurant_booking.settings`, `.gitignore`, docs | `staticfiles/` (generated, gitignored) | Docker build step; **no URL change**; prod `CompressedManifestStaticFilesStorage` | `SECRET_KEY` at build; ordering; `staticfiles` in image; manifest | **Docker `manage.py test` green** incl. 2 profile errors; `python manage.py check`; `collectstatic` output; no local regression |
| DEF-11 naive datetime in test + tz | preventive | `bookings.tests`, `website.forms` | `Booking.booking_datetime`, `USE_TZ` | none | naive→aware; `timezone.make_aware` already used; test data | `RuntimeWarning` gone; `USE_TZ` aware; no break |
| DEF-08 remove `print()` | preventive | `website.views` | none | no output change | trivial | no `print`; page still renders |
| DEF-09 `contact_us` no-op + no form | corrective (low) | `website.views`, `contact_us.html`, `website.forms`, `RestaurantInfo` | `RestaurantInfo` (0 rows) | optional `ContactForm` + POST handling | scope creep; not in MS3 minimum | **(deferred MS3+)**; currently no form; `/book-now/` renders |
| DEF-10 dead `menus` view + missing template | preventive | `website.views` | none | remove dead code; **no URL change** | trivial | `menu_list` still works; no `menus.html` reference; no break |
| DEF-12 no `LICENSE` | (MS1/legal) | repo root | none | add `LICENSE` or document none | licensing intent unconfirmed | doc finding; **not** inventing license |
| DEF-14 `DATABASE_URL`+sqlite `sslmode` | (setup, not app bug) | `restaurant_booking.settings`, docs | `DATABASE_URL` handling | **don't set `DATABASE_URL` for SQLite**; `ssl_require=bool(DATABASE_URL)` | user error; `sslmode` breaks sqlite | documented; `manage.py test` default sqlite works |
| **MS4 Adaptive — Bootstrap 4.5.2→5.x** | adaptive | `website.templates.base`, **all templates**, `static`, `fixes.css` | none | CDN; `data-toggle→data-bs-toggle`, `data-target→data-bs-target`, `thead-dark→table-dark`, form classes; drop jQuery | visual regressions; JS behavior; **no DB**; **no app behavior change** | responsive screenshots before/after; `manage.py test`; **login + cancel + signup + admin + menu + booking regression**; no break |
| **MS4 Adaptive — Python 3.10→3.11/3.12 (+Django 4.2→5.x LTS)** | adaptive | `Dockerfile`, `runtime.txt`, `requirements.txt`, `restaurant_booking`, CI | migrations compatibility | versions; `psycopg2`; `dj_database_url`; `allauth`... | **schema + API + `STATICFILES_STORAGE→STORAGES`**; **large regression**; EOL notes (3.10 EOL; 4.2 EOL) | **full test suite + migrations + Docker + regression**; **NOT MS4 minimum**; schedule separate |
| **MS4 Perfective — booking search/filter + clearer status** | perfective | `bookings.views`, `bookings.templates`, `bookings.urls`, `booking_list` | none | **GET query params** `status`/`date`/sort; **no schema**; `messages` | UX only; preserve own-bookings scoping `user=request.user` | filter subset; cancel message; hide actions on cancelled; `manage.py test`; no break |
| **MS5 Waiting List (DEF-16)** | adaptive + design | `bookings.models`, `bookings.views`, `bookings.urls`, `bookings.templates`, `bookings.admin`, migrations | **new `WaitingList`**; `Booking`/`Table`; FIFO + status | join/leave; **notify/transfer**; access control; depends DEF-06/07 | **schema + concurrency + ordering + eligibility**; **MS5 scope** | full edge-case suite (`M2-waiting-list-acceptance.md`); **NOT MS1–MS4**; planned MS5 |


---

# Milestone 2 — Prioritized Work Plan (Weeks 5–12) + MS3/MS4 focus

**Solo contributor:** Rania Mohamed Esawy · **system stays operational** · **nothing in MS2 changes app code** · **regression testing every milestone** · **commits linked to DEF ids** · setup commits separate from fix commits. Builds on MS1 + this MS2 inventory.

## Prioritization (real defects first; highest severity + safe + high-confidence first)
1. **DEF-01** broken test → make suite green (corrective, medium, trivial, evidence=test run). 
2. **DEF-03** cancel via GET no CSRF → POST + CSRF (corrective **security**, high). 
3. **DEF-02** `number_of_guests` 0/large + no capacity → `MinValueValidator(1)` + capacity + migration (corrective, high). 
4. **DEF-13** Docker `collectstatic` → green in container (corrective operational, high). 
5. **DEF-05 / DEF-15** cancelled reset + actions shown (corrective medium → perfective low). 
6. **DEF-04** no max date (corrective medium). 
7. **DEF-06 / DEF-07** capacity/double-booking + `table` OneToOne/never-assigned (corrective high; **foundation for DEF-16**; schema; pair with MS5). 
8. **MS4 adaptive** + **MS4 perfective**. 
9. **DEF-16 waiting list** (MS5). 10. **preventive** (DEF-08/10/11 + shared validation + tests + docs). 11. low **DEF-09** contact, **DEF-12** license (confirm). 

## Now (after MS1+MS2) → **MS3 (Corrective, end Week 6)** 
branch `m3-corrective`. **Reproduce → root cause → fix → focused test + basic regression → `[M3][DEF-xx]` → update log.** **Minimum 3; recommended 4:**
- **DEF-01** (`bookings/tests/test_forms.py`; correct test; `[M3][DEF-01]`). 
- **DEF-03** (`bookings/views.py`,`bookings/urls.py`,`booking_list.html`; POST+CSRF; `[M3][DEF-03]`). 
- **DEF-02** (`bookings/models.py`,`website/forms.py`,migration,tests; `[M3][DEF-02]`). 
- **DEF-13** (`Dockerfile`,`.dockerignore`,docs; `collectstatic`; Docker test green; `[M3][DEF-13]`). 
Optional: DEF-05, DEF-04, DEF-11. **regression local + Docker; full suite green.**

## **MS4 (Adaptive + Perfective, end Week 8)** 
branch `m4-adaptive-perfective`. **≥1 adaptive + ≥1 perfective; rationale + documented user need + evidence; test modified workflows + **registration (signup) + withdrawal (cancel) + login** still work; docs + log.**
- **Adaptive (recommended): Bootstrap 4.5.2→5.x** (or minimal responsive; stretch Python/Django upgrade separately). 
- **Perfective (recommended): booking search/filter + clearer status/cancel + hide actions on cancelled + empty-state.** 
- **regression: full `manage.py test` + login + cancel + signup + admin + menu + booking + responsive.**

## Week-by-week (Weeks 5–12; solo; two-week submissions)
| Weeks | Milestone | Focus |
|---|---|---|
| **5–6** | **MS3 Corrective** | DEF-01/03/02/13 (+05/04/11); reproduce; fix; tests; regression; log; `[M3][DEF-xx]`; tag `m3`; **end Week 6** |
| **7–8** | **MS4 Adaptive+Perfective** | adaptive (Bootstrap/responsive or runtime); perfective; rationale; tests; **registration+withdrawal+login**; docs+log; tag `m4`; **end Week 8** |
| **9–10** | **MS5 Waiting List + Preventive** (not requested here; planned) | DEF-06/07 + **DEF-16**; `WaitingList`; FIFO/first-eligible; no duplicate; seat-freed transfer; validation+ACL; edge cases; **preventive** (shared validation, split views, `print`/dead, tests); `M2-waiting-list-acceptance.md`; tag `m5`; **end Week 10** |
| **11–12** | **MS6 QA + Handover** (not requested here; planned) | documented **regression suite** (login, search, registration, withdrawal, waiting list, admin); final docs + `M1` update; maintenance history; contribution; **10–15 min demo + final report**; **release tag**; **end Week 12** |

## Definition of done per change (every milestone)
reproduce + evidence → root cause → **minimal** change preserving behavior/features → **focused test + basic regression** → **no other feature breaks (esp. signup/login/cancel/booking/admin)** → **maintenance log updated + before/after** → **commit `[M<n>][DEF-xx]`, separate setup** → **pushed + tag + summary + revision** → **known unresolved defects documented** → **`TESTING (1).md` untouched + no secrets + don't `git add .`**.


---

# Milestone 2 — Initial Test Cases

**Format:** ID · feature · preconditions · steps · expected · type · priority · linked DEF. **Status: not yet executed as a formal suite in MS2** (baseline `manage.py test` + exploratory checks recorded in `M2-maintenance-assessment.md` + `evidence/M2-exploratory-verification.txt`). **Automated + manual.** Restaurant mapping (not course/student).

## Corrective (reproduce + verify fix; MS3)
| ID | Feature | Preconditions | Steps | Expected | Type | Linked |
|---|---|---|---|---|---|---|
| TC-01 | Broken test | `BookingForm(data={})` | `python manage.py test bookings.tests.test_forms` | **green**; asserts `number_of_guests`,`booking_date`,`booking_time`, not `user`/`booking_datetime` | auto | DEF-01 |
| TC-02 | Guests ≥1 | logged-in | create booking `number_of_guests=0` | **invalid** + error; not saved | auto+manual | DEF-02 |
| TC-03 | Guests ≤ capacity | table capacity N | create `number_of_guests=N+1` | **invalid**/rejected; no overbook | auto+manual | DEF-02/DEF-06 |
| TC-04 | Large guests | logged-in | `number_of_guests=9999` | **invalid**/policy; not saved | auto | DEF-02 |
| TC-05 | Negative guests | logged-in | `-1` | invalid (already `>=0`) | auto | DEF-02 |
| TC-06 | Cancel requires POST+CSRF | logged-in owns booking | **GET** `/bookings/cancel/<pk>/` | **NOT cancelled** (confirmation page/405); **no** side effect | auto+security | DEF-03 |
| TC-07 | Cancel with POST+CSRF | logged-in owns | **POST** + `{% csrf_token %}` | `cancelled`; redirect; message | auto | DEF-03 |
| TC-08 | Cancel CSRF rejected | logged-in | POST **no** token | **403**; not cancelled | auto+security | DEF-03 |
| TC-09 | Cancel ownership | user B | cancel user A's booking | **404**; not cancelled | auto | (positive baseline) |
| TC-10 | Cancel not logged in | anonymous | `/bookings/cancel/<pk>/` | **302**→login; not cancelled | auto | (baseline) |
| TC-11 | No double-booking | table+time booked | create overlapping same table/time | **rejected**/no double; respects capacity | auto | DEF-06 |
| TC-12 | Table assigned | table exists | create booking | `booking.table` set (not `N/A`); capacity checked | auto | DEF-07 |
| TC-13 | No upper date bound | logged-in | `booking_date=2099-01-01` | **invalid** (horizon) | auto | DEF-04 |
| TC-14 | Past rejected | logged-in | past date/time | invalid "must be in the future" | auto | (baseline) |
| TC-15 | booking_time choices | logged-in | time not in 12:00–22:00/30 | invalid choice; `00:30` rejected | auto | (baseline) |
| TC-16 | Cancelled not reset | cancelled booking | **edit** cancelled then save | stays `cancelled`; not `pending`; (optionally blocked) | auto | DEF-05 |
| TC-17 | Cancelled actions | cancelled | view My Bookings | Edit/Cancel **hidden or blocked** | manual/auto | DEF-15 |
| TC-18 | tz-aware | — | create/validate | no `naive datetime` `RuntimeWarning`; `USE_TZ` aware | auto | DEF-11 |
| TC-19 | Docker tests | Docker | `docker compose exec web python manage.py test` | **green incl. 2 profile errors resolved**; `collectstatic` run | auto | DEF-13 |
| TC-20 | Contact form | `/book-now/` | (MS3+; currently no form) | **(deferred)**; currently renders | manual | DEF-09 |

## Adaptive + Perfective (MS4)
| ID | Feature | Steps | Expected | Linked |
|---|---|---|---|---|
| TC-A1 | Bootstrap 5 upgrade | home/menu/booking/admin at mobile/tablet/desktop | responsive intact; no break | MS4 adaptive |
| TC-A2 | Runtime upgrade (if chosen) | full suite + Docker on new version | green; no regressions | MS4 adaptive (separate) |
| TC-P1 | Booking filter/search | filter by status/date/sort on My Bookings | correct subset; **own bookings only** | MS4 perfective |
| TC-P2 | Clearer status/cancel | cancel a booking | clear `cancelled` + success message; hide actions | MS4 perfective / DEF-15 |
| TC-R1 | Registration still works | signup→login | account created + login | MS4 requirement |
| TC-R2 | Withdrawal still works | cancel booking | `cancelled` | MS4 requirement |
| TC-R3 | Login still works | login/logout | session; `/profile` | MS4 requirement |
| TC-R4 | Admin still works | `/admin/` CRUD | unchanged | regression |

## Waiting List (MS5; see `M2-waiting-list-acceptance.md` for full AC)
Edge cases: full/no-table · withdrawal frees seat · **duplicate request** · **empty waiting list** · **invalid user/action** · capacity fit · **FIFO + first-eligible ordering** · cancelled interplay · `@login_required` + own-only · no seat-free no-transfer · status updates. (Restaurant, not course/student.)

## Preventive (MS5)
No duplicated validation (create/update) · split view responsibilities · remove `print`/dead `menus` · `naive datetime` fix · **add/keep tests** · docs.


---

# Milestone 2 — Waiting List: Acceptance Criteria (draft for MS5)

**Status:** **acceptance criteria defined in MS2; implementation NOT started** (scheduled **MS5**, Weeks 9–10). **Solo.** Restaurant mapping (not course/student). Depends on **DEF-06/DEF-07** (capacity + `table` FK + assignment). 

## Scope
A registered user can **join a waiting list** when **no table is available** (matching capacity at the requested date/time), is notified in order, and is moved to a confirmed booking when a seat becomes available, with **no duplicates**. (Guide: "course full"→here **no available table**; "course registration/withdrawal"→**create/cancel booking**; `WaitingList(user, booking_datetime/date+time, number_of_guests, created_at, status)`.)

## Acceptance criteria

### Joining
- AC1. Only **authenticated** users can join (`@login_required`); anonymous → redirect to login. 
- AC2. Join allowed **only when no table is available** (no free table with `capacity ≥ number_of_guests` at that `booking_datetime`); if a table **is** available, user books directly (not added to waiting list). 
- AC3. **Validation:** `number_of_guests ≥ 1`, **`number_of_guests ≤ capacity`** of some table, **booking_datetime in the future**, **booking_time within restaurant hours**, valid fields. Invalid → error, **not** added. 
- AC4. **No duplicate:** same user + same `booking_datetime`/slot + same party → cannot have **two** active waiting-list entries; repeat attempt → no duplicate (idempotent). 
- AC5. Entry created with `status` (e.g. `waiting`), `created_at`, `user`, `booking_datetime`, `number_of_guests`. 

### Ordering
- AC6. **FIFO** by `created_at`. 
- AC7. **First-eligible ordering:** the **first waiting user who is eligible** for the freed seat (party size fits freed capacity + still valid time + still waiting) is selected; skipped non-eligible users don't block; later users can't jump ahead. 

### Seat becomes available
A table frees up when a **booking is cancelled/withdrawn** or a **table/capacity is added**:
- AC8. **First-eligible** waiting user is converted to a **confirmed/pending booking** on a suitable table; status updated (`waiting → offered/confirmed`); **clear status message** + notification; removed/updated in waiting list. 
- AC9. **No seat freed → no transfer.** Nothing changes when no eligible seat. 
- AC10. A freed seat is **not given to a non-eligible** user (too-large party, expired time, duplicate, inactive). 
- AC11. The newly-created booking respects **no-double-booking + capacity** (DEF-06) and **`table` FK** (DEF-07). 

### Leaving / invalid
- AC12. User can **leave/withdraw** from waiting list; own entry only (`user=request.user`); non-owner → 404. 
- AC13. **Invalid user / action** (e.g. joining when a table exists, duplicate, invalid input, acting on others' entries, re-triggering transfer) → **error, no state corruption**; `@login_required`. 
- AC14. **Withdrawal of the original booking** + **cancelled** interplay handled; cancelled entries removed/updated. 

### Edge cases (must test, MS5)
- **full course/slot** (no table), **withdrawal** frees seat, **duplicate request**, **empty waiting list**, **invalid user/action**, **capacity fit** (party size), **ordering/FIFO + first-eligible**, **no seat freed**, **table added later**, **already-confirmed** vs **waiting**, **not-logged-in**, **non-owner**, **invalid booking_time**, **past**. 

### Constraints
- **No break to existing behavior:** create/edit/cancel booking, **login + logout**, **signup + withdrawal (cancel)**, **admin**, **menu**, **`@login_required` + own-only (404)**, **CSRF**, existing `Booking` status flow; `manage.py test` **green**; **`@transaction.atomic` + no race** for seat-freed transfer (concurrency); **schema migration** for `WaitingList`; **admin** registration; **docs + maintenance log** updated. 
- **MS2 delivers only these acceptance criteria + planning**; no code in MS2.
