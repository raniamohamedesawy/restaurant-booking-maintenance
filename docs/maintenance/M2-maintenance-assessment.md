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
See **`MAINTENANCE_LOG.md`** (canonical). Counts: **17 maintenance requests** (`DEF-01…DEF-15`, `DEF-16` waiting-list, `DEF-13/14`, etc.). **≥3 genuine corrective** + **adaptive** + **perfective** + **preventive** + **waiting-list request** all present. Non-defects noted (booking-time choices; `must-be-in-future`; `Prevent past booking`; `404`/`access control` positive; `login_required`; `CSRF` on POST; `Prevent duplicate`... where actually true). **Known baseline defects are recorded, not fixed in MS2.**

## Outputs (this milestone)
- `MAINTENANCE_LOG.md` — triaged log (**≥6; incl. waiting-list DEF-16**). 
- `M2-impact-analysis.md` — **impact analysis matrix**. 
- `M2-work-plan.md` — **prioritized plan Weeks 5–12**. 
- `M2-test-cases.md` — **initial test cases + acceptance**. 
- `M2-waiting-list-acceptance.md` — **Waiting List acceptance criteria**. 
- `evidence/M2-exploratory-verification.txt`.
