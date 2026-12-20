# TESTING DOCUMENTATION
## Restaurant Booking App – M6 Final QA

---

## 1. Test Strategy

The testing strategy follows a layered approach:

1. **Unit Tests** – Model and form validation tests
2. **Integration Tests** – View and URL resolution tests
3. **Regression Tests** – End-to-end workflow tests (Login, Registration, Booking CRUD, Waiting List, Admin)
4. **Edge Case Tests** – Boundary and error condition tests

---

## 2. Test Suite Overview

| Test File | Description | Test Count |
|-----------|-------------|------------|
| `test_models.py` | Booking model string representation | 1 |
| `test_forms.py` | BookingForm validation (missing fields, zero guests) | 2 |
| `test_urls.py` | URL resolution for all views | 9 |
| `test_views.py` | View behavior (profile, cancel GET/POST/CSRF/non-owner/login) | 7 |
| `test_waiting_list.py` | Waiting list AC1–AC13 (login required, table available check, duplicate, FIFO, seat promotion, leave, view) | 13 |
| `test_waiting_list_edge_cases.py` | M5 edge cases (10 tests: full table, withdrawal, duplicate, empty, invalid user, invalid action, FIFO, capacity, race condition) | 10 |
| `test_m6_regression.py` | M6 regression suite (17 tests: Login x3, Menu Search x3, Registration x2, Withdrawal x3, Waiting List x3, Admin x3) | 17 |
| `test_m4_home_ui.py` | M4 home UI tests (Bootstrap 5, CSS variables, responsive, images) | 5 |
| **Total** | | **68** |

---

## 3. Regression Test Cases (M6 Part A)

| TC ID | Feature | Preconditions | Expected Result | Status |
|-------|---------|---------------|-----------------|--------|
| TC-01 | Login | User account exists | HTTP 302; session authenticated | PASS |
| TC-02 | Login | Login page accessible | HTTP 200; user NOT authenticated | PASS |
| TC-03 | Login | No active session | HTTP 302 redirect to login | PASS |
| TC-04 | Menu Search | MenuPost objects exist | HTTP 200; titles and images rendered | PASS |
| TC-05 | Menu Search | MenuPost with pk exists | HTTP 200; item title and content rendered | PASS |
| TC-06 | Menu Search | MenuPost has image | HTTP 200; image URL present | PASS |
| TC-07 | Registration | Signup accessible; no duplicate user | HTTP 302; user record created | PASS |
| TC-08 | Registration | User exists | HTTP 200; no duplicate user | PASS |
| TC-09 | Withdrawal | User has pending booking | HTTP 200; booking status still pending (GET) | PASS |
| TC-10 | Withdrawal | User has pending booking | HTTP 302; booking status = cancelled (POST) | PASS |
| TC-11 | Withdrawal | User has waiting entry | HTTP 302; entry status = cancelled | PASS |
| TC-12 | Waiting List | All tables occupied | HTTP 302; waiting entry created | PASS |
| TC-13 | Waiting List | User has waiting entry | HTTP 302; only 1 entry (no duplicate) | PASS |
| TC-14 | Waiting List | Multiple users join | 3 entries; FIFO order preserved | PASS |
| TC-15 | Admin | Superuser exists | HTTP 200; admin dashboard loads | PASS |
| TC-16 | Admin | Superuser logged in; booking exists | HTTP 200; booking listed in admin | PASS |
| TC-17 | Admin | Superuser logged in; waiting entry exists | HTTP 200; entry listed in admin | PASS |

---

## 4. Edge Case Test Coverage (M5 Part D)

| # | Edge Case | Test Method | Result |
|---|-----------|-------------|--------|
| 1 | Table full → join waiting list | `test_table_full_allows_waiting_list` | PASS |
| 2 | User withdraws from waiting list | `test_user_withdraws_from_waiting_list` | PASS |
| 3 | Duplicate waiting-list request | `test_duplicate_waiting_entry_rejected` | PASS |
| 4 | Empty waiting list view | `test_empty_waiting_list_view` | PASS |
| 5 | Invalid student (unauthenticated) | `test_unauthenticated_cannot_join_waiting_list` | PASS |
| 6 | Invalid action (accept non-offered) | `test_accept_non_offered_entry_rejected` | PASS |
| 7 | Multiple students waiting (FIFO) | `test_multiple_students_fifo_order` | PASS |
| 8 | Capacity limit (party too large) | `test_party_too_large_for_any_table` | PASS |
| 9 | Race condition (two students claim same seat) | `test_two_students_claim_same_offered_seat` | PASS |

---

## 5. How to Run Tests

```bash
# Run all tests
python manage.py test

# Run specific test file
python manage.py test bookings.tests.test_m6_regression

# Run with verbose output
python manage.py test --verbosity 2

# Run specific test case
python manage.py test bookings.tests.test_m6_regression.RegressionTestSuite.test_login_valid_credentials
```

---

## 6. Test Evidence

All tests were executed using Django's built-in test runner with SQLite in-memory database. Test output confirms:

```
Ran 68 tests in 35.656s
OK
```

No failures, no errors. All 68 tests pass.

---

## 7. Test Environment

- **Python:** 3.11.9
- **Django:** 4.2.15
- **Database:** SQLite (in-memory for tests)
- **OS:** Windows 11 (PowerShell)

---

## 8. Continuous Integration Recommendation

For future development, it is recommended to:
1. Add tests to a CI pipeline (GitHub Actions)
2. Run tests on every pull request
3. Maintain 100% test pass rate before merging
4. Add new tests for any new feature
