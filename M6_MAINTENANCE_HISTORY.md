# MAINTENANCE HISTORY
## Restaurant Booking App

Complete history of all maintenance performed across milestones M1 through M6.

---

## Milestone M1 – Baseline

| Date | Type | Description | Files Affected |
|------|------|-------------|----------------|
| M1 | Initial | Initial Django project setup with Booking, Table models; basic CRUD views; authentication via allauth | All core files |

---

## Milestone M2 – Assessment

| Date | Type | Description | Files Affected |
|------|------|-------------|----------------|
| M2 | Assessment | System assessment; identified defects and maintenance needs | Documentation only |

---

## Milestone M3 – Corrective Maintenance

| ID | Date | Type | Description | Status |
|----|------|------|-------------|
| DEF-01 | M3 | Corrective | Fixed naive vs aware datetime bug in booking validation | RESOLVED |
| DEF-02 | M3 | Corrective | Enforced `number_of_guests >= 1` (form + DB constraint) | RESOLVED |
| DEF-03 | M3 | Corrective | Changed cancellation to POST+CSRF only; GET shows confirmation | RESOLVED |
| DEF-04 | M3 | Corrective | Added 180-day maximum booking window | RESOLVED |
| DEF-05 | M3 | Corrective | Blocked editing cancelled bookings | RESOLVED |
| DEF-06/07 | M3 | Corrective | Added table availability validation on create/update | RESOLVED |
| DEF-16 | M3 | Corrective | Implemented waiting list processing on seat freed | RESOLVED |

**Files modified:** `website/forms.py`, `bookings/models.py`, `bookings/views.py`, `bookings/migrations/`

---

## Milestone M4 – Adaptive & Perfective Maintenance

| ID | Date | Type | Description | Status |
|----|------|------|-------------|--------|
| M4-AD-01 | M4 | Adaptive | Bootstrap 4.5.2 → 5.3.3 migration; removed jQuery/Popper | RESOLVED |
| M4-AD-02 | M4 | Adaptive | Added `X-UA-Compatible` and restrictive viewport meta tags | RESOLVED |
| M4-AD-03 | M4 | Adaptive | Added `loading="lazy"` + `decoding="async"` to all images | RESOLVED |
| M4-PF-01 | M4 | Perfective | Home UI improvements: hero fallback, empty states, responsive grid | RESOLVED |
| M4-PF-02 | M4 | Perfective | Active navigation state (current page highlight) | RESOLVED |
| M4-PF-03 | M4 | Perfective | Back-to-top button with smooth scroll | RESOLVED |

**Files modified:** `website/templates/base.html`, `static/css/fixes.css`, `static/js/scripts.js` (new), all website HTML templates

---

## Milestone M5 – Waiting List & Preventive Maintenance

| ID | Date | Type | Description | Status |
|----|------|------|-------------|--------|
| M5-01 | M5 | Preventive | Extracted duplicated table-availability logic into `bookings/services.py` | RESOLVED |
| M5-02 | M5 | Waiting List | Added OFFERED status flow: freed seats offered first, user must accept | RESOLVED |
| M5-03 | M5 | Waiting List | Added `accept_waiting_offer` view + URL | RESOLVED |
| M5-04 | M5 | Waiting List | Updated `waiting_list.html` with Accept/Decline buttons | RESOLVED |
| M5-05 | M5 | Testing | Updated existing test to match new OFFERED flow | RESOLVED |
| M5-06 | M5 | Testing | Added 10 edge case tests (full table, withdrawal, duplicate, empty list, invalid user, invalid action, FIFO, capacity, race condition) | RESOLVED |
| M5-07 | M5 | Documentation | Created module diagram and status state machine | RESOLVED |
| M5-08 | M5 | Documentation | Created maintenance request log | RESOLVED |

**Files created:** `bookings/services.py`, `bookings/tests/test_waiting_list_edge_cases.py`, `M5_MODULE_DIAGRAM.md`, `M5_MAINTENANCE_LOG.md`

**Files modified:** `bookings/views.py`, `bookings/urls.py`, `bookings/templates/bookings/waiting_list.html`, `bookings/tests/test_waiting_list.py`

---

## Milestone M6 – Final QA & Handover

| ID | Date | Type | Description | Status |
|----|------|------|-------------|--------|
| M6-01 | M6 | Regression | Created comprehensive regression test suite (17 test cases: Login, Menu Search, Registration, Withdrawal, Waiting List, Admin) | RESOLVED |
| M6-02 | M6 | Documentation | Installation and Setup Guide | RESOLVED |
| M6-03 | M6 | Documentation | User Guide | RESOLVED |
| M6-04 | M6 | Documentation | Maintenance History (this document) | RESOLVED |
| M6-05 | M6 | Documentation | Final Report | RESOLVED |
| M6-06 | M6 | Documentation | Presentation Slides | RESOLVED |
| M6-07 | M6 | Testing | Defect Assessment (no unresolved critical defects) | RESOLVED |
| M6-08 | M6 | Release | Git tag `v1.0.0-release` created | RESOLVED |

**Files created:** `bookings/tests/test_m6_regression.py`, `M6_INSTALLATION_GUIDE.md`, `M6_USER_GUIDE.md`, `M6_MAINTENANCE_HISTORY.md`, `M6_DEFECT_ASSESSMENT.md`, `M6_REPORT.md`, `M6_PRESENTATION.md`

---

## Summary Table

| Milestone | Type | Issues Addressed | Tests Added | Tests Passing |
|-----------|------|-----------------|-------------|---------------|
| M1 | Baseline | — | — | — |
| M2 | Assessment | — | — | — |
| M3 | Corrective | 9 defects | — | — |
| M4 | Adaptive/Perfective | 6 improvements | — | — |
| M5 | Waiting List/Preventive | 8 requests | 10 edge case tests | — |
| M6 | QA/Handover | Regression + Documentation | 17 regression tests | 68/68 |

**Grand Total: 68 tests, all passing (100%).**
