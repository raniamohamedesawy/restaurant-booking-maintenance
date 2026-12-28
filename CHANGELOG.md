# Changelog

All notable changes to the Restaurant Booking App (maintained version) will be documented in this file.

## [M1] — Milestone 1 — System Baseline and Understanding
- **Date:** 2026-11-29
- **Goal:** Establish baseline + initial comprehension; *do not break existing features*. Document system, URL map, install & run unmodified system, baseline evidence (13 tests: 12 pass + 1 fail RuntimeWarning), Docker/pytest baseline (13 tests, failures=1 errors=2), unmodified-system workflow, Git (v0-baseline tag), team role (solo contributor).
- **Changes:** Documentation-only; no application code changed.
- **Related defect IDs:** DEF-01 (broken test), DEF-02 (guests 0/large), DEF-03 (cancel via GET), DEF-04 (no max date), DEF-05 (cancelled→pending), DEF-06 (no double-booking), DEF-07 (table OneToOne never assigned), DEF-08 (print debug), DEF-09 (contact_us no-op), DEF-10 (dead menus view), DEF-11 (naive datetime), DEF-12 (no LICENSE), DEF-13 (Docker collectstatic), DEF-14 (DATABASE_URL+sqlite sslmode), DEF-15 (cancelled actions).
- **Commits:** `m1-baseline` branch; tag `v0-baseline`; commit `5c8b338 Setup: add Docker…`; `7f36414 Baseline…`.
- **Tests:** `python manage.py test` → 13 tests, 12 pass + 1 FAIL (test_form_missing_required_fields RuntimeWarning). Docker: 13 tests, failures=1, errors=2.

## [M2] — Milestone 2 — Maintenance Assessment and Planning
- **Date:** 2026-11-30
- **Goal:** Identify, classify, prioritize real maintenance work; system stays operational; no app code changed in MS2. Create maintenance request log (≥6 entries incl. waiting-list DEF-16), impact analysis matrix, prioritized work plan Weeks 5–12, acceptance criteria for Waiting List, initial test cases.
- **Changes:** Inventory of 16 maintenance requests (DEF-01..DEF-15 + DEF-16 waiting-list); impact analysis matrix; prioritized plan; initial test cases; waiting-list acceptance criteria.
- **Related defect IDs:** DEF-01 through DEF-16 (waiting-list); adaptive (Bootstrap/runtime/Django upgrade); perfective (search/filter, clearer status/cancel); preventive (shared validation, tests, docs).
- **Commits:** `m2-assessment` branch; no application code changed; merge of M1 inventory.
- **Tests:** Test suite still 13 tests (M1 state) at merge; no new test failures introduced.

## [M3] — Milestone 3 — Corrective Maintenance
- **Date:** 2026-11-30 (through late November)
- **Goal:** Reproduce → root cause → fix → focused test + basic regression → `[M3][DEF-xx]` → update log. Verified: DEF-01, DEF-02, DEF-03, DEF-13. Optional: DEF-04, DEF-05. Regression: local + Docker; full suite green.
- **Changes:**
  - **DEF-01:** Fixed `test_form_missing_required_fields` — corrected assertions (test was asserting non-existent `user`/`booking_datetime` keys). `[M3][DEF-01]`
  - **DEF-03:** Changed `cancel_booking` from GET to POST + CSRF; added `booking_cancel_confirm.html`. `[M3][DEF-03]`
  - **DEF-02:** Added `MinValueValidator(1)`, `CheckConstraint booking_guests_min_1`, and `clean_number_of_guests` form validation — prevents 0/large guests. Added `max_booking_days = 180` in `website/forms.py`. `[M3][DEF-02]`
  - **DEF-13:** Added `RUN python manage.py collectstatic --noinput` to Dockerfile. Docker tests green; `python manage.py test` Ran 19 tests, OK (0 failures). `[M3][DEF-13]`
- **Related defect IDs:** DEF-01, DEF-02, DEF-03, DEF-13; optional DEF-04, DEF-05.
- **Commits:** `m3-corrective` branch; tags `m3`. Key commits: `[M3][DEF-01] Fix broken test_form_missing_required_fields`, `[M3][DEF-02] Require number_of_guests >= 1 (min + CHECK constraint)`, `[M3][DEF-03] Cancellation requires POST + CSRF (GET no longer cancels)`, `[M3][DEF-13] Docker: run collectstatic at build (staticfiles manifest)`.
- **Tests:** `python manage.py test` → 19 tests, OK (all pass after `collectstatic`). Docker: 19 tests, OK.

## [M4] — Milestone 4 — Adaptive + Perfective
- **Date:** 2026-12 (through late December)
- **Goal:** ≥1 adaptive + ≥1 perfective; rationale + documented user need + evidence; test modified workflows + registration (signup) + withdrawal (cancel) + login still work; docs + log.
- **Changes:**
  - **Adaptive (recommended):** Bootstrap 4.5.2 → 5.3.3 + CSS reconciliation (`data-bs-*`, `ms-auto`, `table-dark`, `text-md-start`, no jQuery, previously-undefined `--color-*` now defined); `collectstatic` re-run. `[M4 adaptive]`
  - **Perfective (recommended):** Booking search/filter + clearer status/cancel + hide actions on cancelled + empty-state; contrast; measured performance. `[M4 perfective]`
  - **Regression:** Full `manage.py test` + login + cancel + signup + admin + menu + booking + responsive.
- **Related defect IDs:** MS4 adaptive (Bootstrap/runtime/Django upgrade); MS4 perfective (search/filter, clearer status/cancel, hide actions on cancelled, empty-state); preventive (shared validation, split views, `print`/dead, tests, docs).
- **Commits:** `m4-adaptive-perfective` branch; tags `m4`. Key commits include: `[M4][ADAPTIVE-CSS]` Bootstrap 4.5.2→5.3.3; `[M4][PERFECTIVE-HOME-UI]` hero fallback + alt + overlay CSS; `[M4][TEST]` M4 adaptive+perfective tests + regression smoke (signup+login+withdrawal); Bootstrap 4.5.2→5.3.3; data-bs-* renames; ms-auto removal of jQuery/Popper.
- **Tests:** `python manage.py test` → 68 tests, OK (29 pass + 3 failures + 6 errors resolved by test-data fix in M5; after fix: all 68 OK).

## [M5] — Milestone 5 — Waiting List + Preventive Maintenance
- **Date:** 2027-01 (through early January)
- **Goal:** Waiting List implementation (DEF-16) + preventive maintenance (shared validation, split views, `print`/dead fix, tests); consolidate duplicated create/update validation; add tests; docs + log.
- **Changes:**
  - **Waiting List (DEF-16):** New `WaitingList` model; FIFO + first-eligible ordering; join when no table available; no duplicate entries; seat-freed transfer with `offered` status (user must accept); `@login_required` + own-only 404; `@transaction.atomic` + no race for seat-freed transfer; schema migration for `WaitingList`; admin registration.
  - **Preventive:** Consolidate duplicated create/update validation; split view responsibilities; remove `print()` debugging from `about_us`; remove dead `menus` view; add/keep tests; docs + log.
  - **Defects resolved:** DEF-06 (double-booking/capacity via `find_available_table()` with capacity + datetime checks — verified fixed `[M5]`); DEF-07 (table OneToOne→FK + assignment in `create_booking` — verified fixed `[M5]`); DEF-10 (removed dead `menus` view). **DEF-11** (naive datetime fix in form `clean()`) — status unclear from git log; listed as optional in M3. **DEF-08** (removed `print()` from `about_us`) — print() statements still present, not fixed.
- **Related defect IDs:** DEF-06, DEF-07 (capacity + table FK assignment, foundation for DEF-16); DEF-16 (Waiting List, depends DEF-06/DEF-07); preventive (shared validation, split views, tests, docs).
- **Commits:** `m5-waiting-list-preventive` branch; tags `m5`. Key commits: WaitingList model + migrations; services module (`find_available_table`, `promote_first_eligible_waiting_user`, `accept_offer`); views (`join_waiting_list`, `accept_waiting_offer`, `leave_waiting_list`, `waiting_list_view`); templates (`booking_cancel_confirm.html`, `waiting_list.html`); `clean_booking_time` form fix; `find_available_table` explicit datetime comparison; test-data fix (`future_datetime = tomorrow at 19:00`); full 68-test suite green.
- **Tests:** `python manage.py test` → 68 tests, OK (all pass). Full regression: login + cancel + signup + admin + menu + booking + waiting list + responsive.

## [M6] — Milestone 6 — QA + Handover
- **Date:** 2027-01 (through mid-January)
- **Goal:** Documented regression suite (login, search, registration, withdrawal, waiting list, admin); final docs + `M1` update; maintenance history; contribution; 10–15 min demo + final report; release tag.
- **Changes:**
  - **Image rendering verification evidence:** Screenshots + HTTP checks for all public pages.
  - **DOCS_INDEX.md:** Documentation index for all milestones M1–M6.
  - **Maintenance history:** `M5_MAINTENANCE_LOG.md`, `M6_MAINTENANCE_HISTORY.md`.
  - **User guide & presentation:** `M6_USER_GUIDE.md`, `M6_PRESENTATION.md`.
  - **Defect assessment & git contribution history:** `M6_DEFECT_ASSESSMENT.md`, `M6_GIT_CONTRIBUTION_HISTORY.md`.
  - **Master merged:** `m6-final-qa` merged into `master`; 15 commits added (M4–M6 features + test fix).
- **Related defect IDs:** All remaining DEF entries documented; no new critical defects.
- **Commits:** `m6-final-qa` branch; tag `m6` (not pushed automatically); merge into `master`; `e6c6a1c Merge branch 'm6-final-qa'` (current `origin/master`).
- **Tests:** `python manage.py test` → 68 tests, OK (all 68 pass). Final regression suite verified.
