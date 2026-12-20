# M6 – FINAL DEFECT ASSESSMENT
## Restaurant Booking App – Final Quality Assurance

---

## 1. Unresolved Defects

No critical unresolved defects remain. All defects identified during M3 (Corrective), M4 (Adaptive/Perfective), and M5 (Waiting List) milestones have been addressed.

### Defects resolved across all milestones:

| Milestone | Defect ID | Description | Resolution |
|-----------|-----------|-------------|------------|
| M3 | DEF-01 | Naive vs aware datetime bug | Fixed with timezone-aware validation in `website/forms.py` |
| M3 | DEF-02 | `number_of_guests` allows 0 | Added `MinValueValidator(1)` + form validation + DB CHECK constraint |
| M3 | DEF-03 | GET request cancels booking | Changed to POST + CSRF only; GET shows confirmation page |
| M3 | DEF-04 | No upper bound on booking date | Added `MAX_BOOKING_DAYS = 180` validation |
| M3 | DEF-05 | Editing cancelled booking resets to pending | Blocked editing if status == 'cancelled' |
| M3 | DEF-06/07 | Table availability not validated on create/update | Added `find_available_table()` service with capacity + datetime checks |
| M3 | DEF-16 | No waiting list process on seat freed | Implemented `process_seat_freed()` / `promote_first_eligible_waiting_user()` |
| M4 | M4-AD-01 | Bootstrap 4.5.2 → 5.3.3 migration | Completed; all templates updated, jQuery removed |
| M4 | M4-PF-01 | Home UI improvements | Hero fallback, empty states, responsive grid, contrast fixes |
| M5 | M5-01 | Duplicated table-availability logic | Extracted to `bookings/services.py` |
| M5 | M5-02 | Waiting list auto-confirmed booking | Changed to OFFERED status; user must accept |

---

## 2. Known Limitations

The following limitations are documented and accepted. They are **not** defects but known boundaries of the current system:

| ID | Limitation | Impact | Mitigation / Workaround |
|----|-----------|--------|------------------------|
| LIM-01 | Email verification not required (`ACCOUNT_EMAIL_VERIFICATION = "none"`) | Users can register with any email without verification | Acceptable for MVP; can be enabled in production via env var |
| LIM-02 | No real-time notifications when waiting-list seat is offered | Users must manually check waiting list page | Email/SMS notification can be added in future release |
| LIM-03 | No payment integration | Bookings are not linked to payment processing | Out of scope for this maintenance cycle |
| LIM-04 | No table-specific visual floor plan | Users select by capacity only, not specific table | Acceptable for current UX; can be enhanced later |
| LIM-05 | Waiting list offer has no expiry timestamp | Offered seats remain 'offered' until user acts or admin clears | Can add `offered_at` + expiry in future |
| LIM-06 | Single restaurant location only | No multi-location support | Out of scope; single-tenant design |
| LIM-07 | No API endpoints (web-only) | No mobile app or third-party integration | REST API can be added in future version |

---

## 3. Critical Maintenance Request Status

All critical maintenance requests from M3, M4, and M5 have been addressed:

| Request ID | Milestone | Description | Status |
|------------|-----------|-------------|--------|
| M3-DEF-01 through M3-DEF-16 | M3 | All corrective defects | ✅ RESOLVED |
| M4-AD-01 | M4 | Bootstrap 5 migration + CSS variables | ✅ RESOLVED |
| M4-PF-01 | M4 | Home UI perfective improvements | ✅ RESOLVED |
| M5-01 | M5 | Preventive refactoring (services.py) | ✅ RESOLVED |
| M5-02 through M5-08 | M5 | Waiting list enhancements | ✅ RESOLVED |

---

## 4. Regression Test Summary

| Test Suite | Test Cases | Passed | Failed |
|------------|------------|--------|--------|
| Original (M3/M4/M5) | 51 | 51 | 0 |
| M6 Regression | 17 | 17 | 0 |
| **Total** | **68** | **68** | **0** |

**Overall: 68/68 tests passed (100%).** No regressions detected.

---

## 5. Recommendation

The application is **ready for handover**. All known defects are resolved, all maintenance requests are addressed, and the full regression suite passes with 100% success rate. Known limitations (LIM-01 through LIM-07) are documented and acceptable for the current release scope.
