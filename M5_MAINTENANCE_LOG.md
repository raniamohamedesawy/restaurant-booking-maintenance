# MAINTENANCE REQUEST LOG – MILESTONE 5

## Project: Restaurant Booking App
## Milestone: M5 – Waiting List and Preventive Maintenance

---

## Request Log Entries

| ID | Date | Type | Description | Requested By | Status | Related Files |
|----|------|------|-------------|--------------|--------|---------------|
| M5-01 | 2026-12-20 | Preventive | Extract duplicated table-availability logic into shared service (`bookings/services.py`) | Senior Engineer | Done | `bookings/services.py` (new), `bookings/views.py` (refactored) |
| M5-02 | 2026-12-20 | Waiting List | Add OFFERED status flow: freed seats are offered first, user must accept to confirm | Product | Done | `bookings/views.py`, `bookings/services.py`, `bookings/urls.py` |
| M5-03 | 2026-12-20 | Waiting List | Add `accept_waiting_offer` view + URL for users to claim offered seats | Product | Done | `bookings/views.py`, `bookings/urls.py` |
| M5-04 | 2026-12-20 | Waiting List | Update `waiting_list.html` template to show Accept/Decline buttons for offered entries | UX | Done | `bookings/templates/bookings/waiting_list.html` |
| M5-05 | 2026-12-20 | Preventive | Update existing test `test_seat_freed_converts_waiting_to_booking` to match new OFFERED flow | QA | Done | `bookings/tests/test_waiting_list.py` |
| M5-06 | 2026-12-20 | Testing | Add edge case test suite (10 tests): full table, withdrawal, duplicate, empty list, invalid user, invalid action, FIFO, capacity limit, race condition | QA | Done | `bookings/tests/test_waiting_list_edge_cases.py` (new) |
| M5-07 | 2026-12-20 | Documentation | Create module diagram and status state machine | QA | Done | `M5_MODULE_DIAGRAM.md` (new) |
| M5-08 | 2026-12-20 | Documentation | Update maintenance request log | QA | Done | `M5_MAINTENANCE_LOG.md` (this file) |

---

## Impact Analysis

| Component | Change | Risk Level | Impact |
|-----------|--------|------------|--------|
| `bookings/services.py` | New file with `find_available_table()`, `promote_first_eligible_waiting_user()`, `accept_offer()` | Low | Centralizes duplicated logic; no DB changes |
| `bookings/views.py` | Refactored to use shared services; added `accept_waiting_offer()`; updated `cancel_booking()` to offer instead of auto-create | Low | Views are thinner; consistent availability logic |
| `bookings/urls.py` | Added `waiting-list/accept/<pk>/` route | Low | New endpoint only |
| `bookings/templates/bookings/waiting_list.html` | Added Accept/Decline buttons for 'offered' entries; status badges | Low | UI enhancement only |
| `bookings/models.py` | No changes (WaitingList already had 'offered' status) | None | — |
| Database schema | No migrations needed | None | — |
| Existing tests | 1 test updated to match OFFERED flow; 10 new edge case tests added | Low | All 51 tests pass |

---

## Status Mapping (Adapted to Restaurant Booking System)

| Milestone Term | Restaurant Booking Equivalent | Model Value |
|----------------|------------------------------|-------------|
| WAITING | Waiting for a table | `waiting` |
| OFFERED / ELIGIBLE | Seat offered, awaiting confirmation | `offered` |
| ENROLLED | Booking created (pending confirmation by restaurant) | `pending` |
| CANCELLED | Booking/waiting entry cancelled | `cancelled` |
| FULFILLED | Offer accepted, booking created | `fulfilled` |

---

## Test Summary

| Test Suite | Tests | Passed | Failed |
|------------|-------|--------|--------|
| Original booking tests | 41 | 41 | 0 |
| Edge case tests | 10 | 10 | 0 |
| **Total** | **51** | **51** | **0** |

### Edge Case Coverage

| # | Edge Case | Test Method | Result |
|---|-----------|-------------|--------|
| 1 | Table full → join waiting list | `test_table_full_allows_waiting_list` | PASS |
| 2 | User withdraws from waiting list | `test_user_withdraws_from_waiting_list` | PASS |
| 3 | Duplicate waiting-list request | `test_duplicate_waiting_entry_rejected` | PASS |
| 4 | Empty waiting list view | `test_empty_waiting_list_view` | PASS |
| 5 | Invalid student (unauthenticated) | `test_unauthenticated_cannot_join_waiting_list`, `test_unauthenticated_cannot_accept_offer` | PASS |
| 6 | Invalid action (accept non-offered) | `test_accept_non_offered_entry_rejected` | PASS |
| 7 | Multiple students waiting (FIFO) | `test_multiple_students_fifo_order` | PASS |
| 8 | Capacity limit (party too large) | `test_party_too_large_for_any_table` | PASS |
| 9 | Race condition (two students claim same seat) | `test_two_students_claim_same_offered_seat` | PASS |

---

## Files Modified / Created

| File | Action | Purpose |
|------|--------|---------|
| `bookings/services.py` | Created | Shared table-availability and seat-promotion logic |
| `bookings/views.py` | Refactored | Use shared services; OFFERED flow; accept_offer view |
| `bookings/urls.py` | Modified | Added `accept_waiting_offer` URL |
| `bookings/templates/bookings/waiting_list.html` | Modified | Accept/Decline buttons for offered entries |
| `bookings/tests/test_waiting_list.py` | Modified | Updated test to match OFFERED flow |
| `bookings/tests/test_waiting_list_edge_cases.py` | Created | 10 edge case tests |
| `M5_MODULE_DIAGRAM.md` | Created | Module diagram and status state machine |
| `M5_MAINTENANCE_LOG.md` | Created | This maintenance log |

---

## Conclusion

Milestone 5 completed successfully:
- ✅ Waiting list feature enhanced with OFFERED status flow
- ✅ Duplicate prevention enforced (DB constraint + application check)
- ✅ First-eligible (FIFO) ordering maintained
- ✅ Seat promotion process: offer → user accepts → booking created
- ✅ Enrollment limits (table capacity) enforced
- ✅ Input validation via BookingForm
- ✅ Access controls (login_required, user-owned entries)
- ✅ Preventive refactoring: duplicated logic centralized in services.py
- ✅ Edge case testing: all 9 scenarios covered and passing
- ✅ All 51 tests pass with no regressions
