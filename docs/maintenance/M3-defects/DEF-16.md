# DEF-16 — Waiting List Feature (M3 Adaptive — New Feature)

- **Category:** adaptive (new feature) · **Severity:** high · **Owner:** Rania Mohamed Esawy · **Status:** fixed / verified · **Commit:** `[M3][DEF-16]`
- **MS2 link:** Acceptance criteria defined in `M2-waiting-list-acceptance.md` (MS2); implementation done in M3.
- **Depends on:** DEF-06 (table availability + capacity) and DEF-07 (ForeignKey table + auto-assign) — both fixed in M3.

## Feature Summary

A registered user can **join a waiting list** when **no table is available** (matching capacity at the requested date/time), is notified in order (FIFO + first-eligible), and is moved to a confirmed booking when a seat becomes available, with **no duplicates**.

## Acceptance Criteria Implemented

| AC | Description | Status |
|----|-------------|--------|
| AC1 | Only authenticated users can join (`@login_required`) | ✅ |
| AC2 | Join allowed only when no table is available | ✅ |
| AC3 | Validation: guests ≥ 1, guests ≤ capacity, datetime in future, time within hours | ✅ |
| AC4 | No duplicate waiting-list entries (same user + slot + party size) | ✅ |
| AC5 | Entry created with status='waiting', created_at, user, booking_datetime, number_of_guests | ✅ |
| AC6 | FIFO ordering by created_at | ✅ |
| AC7 | First-eligible ordering for freed seats | ✅ |
| AC8 | First-eligible waiting user converted to booking when seat freed | ✅ |
| AC9 | No seat freed → no transfer | ✅ |
| AC10 | Not given to non-eligible user (too-large party, expired, inactive) | ✅ |
| AC12 | User can leave/withdraw from waiting list (own entry only) | ✅ |
| AC13 | Invalid user/action → error, no state corruption | ✅ |
| AC14 | Withdrawal/cancelled interplay handled | ✅ |

## Edge Cases Tested

- Full slot (no table available) → join waiting list
- Withdrawal frees seat → first eligible waiting user gets booking
- Duplicate request → rejected (no duplicate entry)
- Empty waiting list → no transfer
- Invalid user/action → error, 404 for non-owner
- Capacity fit → party too large for any table stays waiting
- FIFO + first-eligible ordering → verified
- Not-logged-in → redirect to login

## Changed files

- `bookings/models.py`: Added `WaitingList` model with `user`, `booking_datetime`, `number_of_guests`, `status`, `created_at`, `UniqueConstraint` on `(user, booking_datetime, number_of_guests)`
- `bookings/migrations/0006_waitinglist_and_more.py`: Migration for `WaitingList` model
- `bookings/views.py`: Added `join_waiting_list`, `leave_waiting_list`, `waiting_list_view`, `process_seat_freed`; updated `cancel_booking` to call `process_seat_freed`
- `bookings/urls.py`: Added `/bookings/waiting-list/join/`, `/bookings/waiting-list/leave/<pk>/`, `/bookings/waiting-list/`
- `bookings/templates/bookings/waiting_list.html`: Template for viewing/managing waiting list entries
- `bookings/admin.py`: Registered `WaitingList` in Django admin
- `bookings/tests/test_waiting_list.py`: 13 tests covering all ACs and edge cases

## Focused test + regression

- `python manage.py test` → **41 tests OK** (28 original + 13 new) (no regression).
- All 13 waiting list tests pass, covering AC1–AC14 and edge cases.

## Scope / honest note

New schema (`WaitingList` model + migration). No break to existing create/edit/cancel/login/signup flows. Provides foundation for future notification system when seats become available.