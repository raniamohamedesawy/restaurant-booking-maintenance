# MILESTONE 6 – FINAL PRESENTATION SLIDES
## Restaurant Booking App – Final QA & Handover

**Duration:** 10–15 minutes  
**Presenter:** Senior QA Engineer / Software Maintenance Manager  
**Version:** v1.0.0-release  

---

## Slide 1: Title Slide

```
╔═══════════════════════════════════════════════════════════════════╗
║                                                                  ║
║     Restaurant Booking App                                       ║
║     Milestone 6 – Final Quality Assurance & Handover            ║
║                                                                  ║
║     Version: v1.0.0-release                                      ║
║     Date: December 2026                                          ║
║     Presenter: Senior QA Engineer                                ║
║                                                                  ║
╚═══════════════════════════════════════════════════════════════════╝
```

**Talking Points:**
- Welcome and introduction to the Restaurant Booking App
- Overview of Milestone 6 objectives
- What we'll cover in this 10–15 minute demonstration

---

## Slide 2: Agenda

```
═════════════════════════════════════════════════════════════════
  AGENDA (10-15 minutes)
═════════════════════════════════════════════════════════════════

  1.  Original System (2 min)
  2.  Initial Defects (1 min)
  3.  Bug Fixes – Corrective Maintenance (2 min)
  4.  Adaptive Improvements (2 min)
  5.  Perfective Improvements (2 min)
  6.  Waiting-List Functionality (2 min)
  7.  Preventive Refactoring (1 min)
  8.  Final Regression Testing (1 min)
  9.  Conclusion & Handover (1 min)

═════════════════════════════════════════════════════════════════
```

---

## Slide 3: Original System (Baseline)

```
╔═══════════════════════════════════════════════════════════════════╗
║  ORIGINAL SYSTEM (M1 Baseline)                                   ║
║                                                                  ║
║  Core Features:                                                  ║
║  • User authentication (signup, login, logout) via Django Allauth║
║  • Create, view, update, cancel bookings                         ║
║  • Browse restaurant menu with images                            ║
║  • Profile page with booking history                             ║
║  • Django admin for staff management                             ║
║                                                                  ║
║  Technology Stack:                                               ║
║  • Django 4.2.15                                                 ║
║  • Bootstrap 4.5.2 (with jQuery dependency)                      ║
║  • SQLite (development)                                          ║
║                                                                  ║
║  Known Issues at Baseline:                                       ║
║  • 9 critical defects identified                                 ║
║  • Duplicated table-availability logic                           ║
║  • Outdated Bootstrap 4.5.2                                      ║
╚═══════════════════════════════════════════════════════════════════╝
```

**Demo:** Show the original homepage, booking form, and menu pages.

---

## Slide 4: Initial Defects

```
╔═══════════════════════════════════════════════════════════════════╗
║  INITIAL DEFECTS (Identified in M2 Assessment)                   ║
║                                                                  ║
║  DEF-01: Naive vs aware datetime handling                        ║
║  DEF-02: number_of_guests allowed 0                              ║
║  DEF-03: GET request could cancel bookings (SECURITY)            ║
║  DEF-04: No upper bound on booking date                          ║
║  DEF-05: Cancelled bookings could be edited                      ║
║  DEF-06/07: Table availability not validated                     ║
║  DEF-16: No waiting list seat promotion process                  ║
║                                                                  ║
║  Impact:                                                         ║
║  • Security vulnerability (GET cancellation)                     ║
║  • Data integrity issues (invalid guest counts)                  ║
║  • Poor user experience (no validation, duplicate logic)         ║
║                                                                  ║
║  All 9 defects RESOLVED in M3                                    ║
╚═══════════════════════════════════════════════════════════════════╝
```

**Demo:** Show the booking form validation, cancellation confirmation page.

---

## Slide 5: Bug Fixes – Corrective Maintenance (M3)

```
╔═══════════════════════════════════════════════════════════════════╗
║  CORRECTIVE MAINTENANCE (M3)                                     ║
║                                                                  ║
║  All 9 Defects Resolved:                                         ║
║                                                                  ║
║  1.  DEF-01: Timezone-aware datetime validation                  ║
║  2.  DEF-02: MinValueValidator(1) + DB CHECK constraint          ║
║  3.  DEF-03: POST + CSRF only for cancellation                   ║
║  4.  DEF-04: MAX_BOOKING_DAYS = 180                              ║
║  5.  DEF-05: Block editing cancelled bookings                    ║
║  6-7. DEF-06/07: find_available_table() service                  ║
║  8.  DEF-16: process_seat_freed() for waiting list               ║
║                                                                  ║
║  Result: All critical defects eliminated                         ║
╚═══════════════════════════════════════════════════════════════════╝
```

**Demo:** Try to cancel a booking with GET (shows confirmation, doesn't cancel), try to book with 0 guests (shows validation error).

---

## Slide 6: Adaptive Improvements (M4)

```
╔═══════════════════════════════════════════════════════════════════╗
║  ADAPTIVE MAINTENANCE (M4)                                       ║
║                                                                  ║
║  1. Bootstrap 4.5.2 → 5.3.3 Migration                            ║
║     • Removed jQuery and Popper.js dependencies                  ║
║     • Updated all CSS classes (thead-dark → table-dark, etc.)    ║
║                                                                  ║
║  2. Browser Compatibility                                        ║
║     • Added X-UA-Compatible meta tag                             ║
║     • Added restrictive viewport for mobile                      ║
║                                                                  ║
║  3. Image Optimization                                           ║
║     • loading="lazy" on all images                               ║
║     • decoding="async" for non-blocking decode                   ║
║                                                                  ║
║  4. CSS Variable Reconciliation                                  ║
║     • Defined all previously undefined --color-* variables       ║
╚═══════════════════════════════════════════════════════════════════╝
```

**Demo:** Show the website on different screen sizes, inspect meta tags in browser dev tools.

---

## Slide 7: Perfective Improvements (M4)

```
╔═══════════════════════════════════════════════════════════════════╗
║  PERFECTIVE MAINTENANCE (M4)                                     ║
║                                                                  ║
║  1. Home UI Improvements                                         ║
║     • Hero image fallback                                        ║
║     • Empty states with clear messaging                          ║
║     • Responsive image grid                                      ║
║     • Improved color contrast                                    ║
║                                                                  ║
║  2. Active Navigation State                                      ║
║     • Current page highlighted in navbar                         ║
║     • aria-current="page" for accessibility                      ║
║                                                                  ║
║  3. Back-to-Top Button                                           ║
║     • Appears after 300px scroll                                 ║
║     • Smooth scroll to top                                       ║
║     • ARIA-labeled for accessibility                             ║
╚═══════════════════════════════════════════════════════════════════╝
```

**Demo:** Scroll down the page to show back-to-top button, navigate between pages to show active state.

---

## Slide 8: Waiting-List Functionality (M5)

```
╔═══════════════════════════════════════════════════════════════════╗
║  WAITING-LIST ENHANCEMENT (M5)                                   ║
║                                                                  ║
║  Status Flow:                                                    ║
║                                                                  ║
║   waiting  →  offered  →  fulfilled                              ║
║      ↘                         ↘                                  ║
║     cancelled ─────────────────┘                                  ║
║                                                                  ║
║  Key Features:                                                   ║
║  • Join waiting list when no table available                     ║
║  • Prevent duplicate entries (same user + slot + size)           ║
║  • FIFO ordering by created_at                                   ║
║  • Seat offered to first eligible user on cancellation           ║
║  • User must accept offer to create booking                      ║
║  • User can leave/decline at any time                            ║
║  • Access control: login_required + ownership check              ║
╚═══════════════════════════════════════════════════════════════════╝
```

**Demo:** Show waiting list page, accept/decline buttons, status badges.

---

## Slide 9: Preventive Refactoring (M5)

```
╔═══════════════════════════════════════════════════════════════════╗
║  PREVENTIVE REFACTORING (M5)                                     ║
║                                                                  ║
║  Problem:                                                        ║
║  Table-availability logic duplicated in 4 views:                 ║
║  • create_booking                                                ║
║  • update_booking                                                ║
║  • join_waiting_list                                             ║
║  • process_seat_freed                                            ║
║                                                                  ║
║  Solution:                                                       ║
║  Created bookings/services.py with:                              ║
║  • find_available_table()                                        ║
║  • promote_first_eligible_waiting_user()                         ║
║  • accept_offer()                                                ║
║                                                                  ║
║  Result: Single source of truth; all 68 tests pass               ║
╚═══════════════════════════════════════════════════════════════════╝
```

**Demo:** Show services.py file, explain how it centralizes logic.

---

## Slide 10: Final Regression Testing (M6)

```
╔═══════════════════════════════════════════════════════════════════╗
║  FINAL REGRESSION TESTING (M6 Part A)                            ║
║                                                                  ║
║  Test Coverage:                                                  ║
║                                                                  ║
║  ┌─────────────────┬────────┬─────────┬─────────┐               ║
║  │ Workflow        │ Tests  │ Passed  │ Failed  │               ║
║  ├─────────────────┼────────┼─────────┼─────────┤               ║
║  │ Login           │ 3      │ 3       │ 0       │               ║
║  │ Menu Search     │ 3      │ 3       │ 0       │               ║
║  │ Registration    │ 2      │ 2       │ 0       │               ║
║  │ Withdrawal      │ 3      │ 3       │ 0       │               ║
║  │ Waiting List    │ 3      │ 3       │ 0       │               ║
║  │ Admin Workflows │ 3      │ 3       │ 0       │               ║
║  ├─────────────────┼────────┼─────────┼─────────┤               ║
║  │ TOTAL           │ 17     │ 17      │ 0       │               ║
║  └─────────────────┴────────┴─────────┴─────────┘               ║
║                                                                  ║
║  Plus 51 original tests = 68/68 passing (100%)                  ║
╚═══════════════════════════════════════════════════════════════════╝
```

**Demo:** Run `python manage.py test` and show the "OK" result.

---

## Slide 11: Defect Assessment

```
╔═══════════════════════════════════════════════════════════════════╗
║  FINAL DEFECT ASSESSMENT (M6 Part B)                             ║
║                                                                  ║
║  Unresolved Critical Defects: NONE                               ║
║                                                                  ║
║  All defects from M3, M4, M5 resolved                           ║
║                                                                  ║
║  Known Limitations (documented, not defects):                    ║
║  • LIM-01: Email verification not required                       ║
║  • LIM-02: No real-time notifications for waiting list           ║
║  • LIM-03: No payment integration                                ║
║  • LIM-04: No visual floor plan                                  ║
║  • LIM-05: No offer expiry timestamp                             ║
║  • LIM-06: Single location only                                  ║
║  • LIM-07: Web-only (no API)                                     ║
║                                                                  ║
║  Status: READY FOR HANDOVER                                      ║
╚═══════════════════════════════════════════════════════════════════╝
```

---

## Slide 12: Documentation Deliverables

```
╔═══════════════════════════════════════════════════════════════════╗
║  FINAL DOCUMENTATION (M6 Part C)                                 ║
║                                                                  ║
║  1. Installation and Setup Guide                                 ║
║     (M6_INSTALLATION_GUIDE.md)                                   ║
║                                                                  ║
║  2. User Guide                                                   ║
║     (M6_USER_GUIDE.md)                                           ║
║                                                                  ║
║  3. Maintenance History                                          ║
║     (M6_MAINTENANCE_HISTORY.md)                                  ║
║                                                                  ║
║  4. Defect Assessment                                            ║
║     (M6_DEFECT_ASSESSMENT.md)                                    ║
║                                                                  ║
║  5. Testing Documentation                                        ║
║     (M6_TESTING_DOCUMENTATION.md)                                ║
║                                                                  ║
║  6. Final Report                                                 ║
║     (M6_REPORT.md)                                               ║
║                                                                  ║
║  7. Git Contribution History                                     ║
║     (M6_GIT_CONTRIBUTION_HISTORY.md)                             ║
║                                                                  ║
║  8. Module Diagram                                               ║
║     (M5_MODULE_DIAGRAM.md)                                       ║
╚═══════════════════════════════════════════════════════════════════╝
```

---

## Slide 13: Final Report Summary

```
╔═══════════════════════════════════════════════════════════════════╗
║  FINAL REPORT (M6 Part D) – 15 Sections                          ║
║                                                                  ║
║  1.  Project Introduction                                        ║
║  2.  Original System Baseline                                    ║
║  3.  System Architecture                                         ║
║  4.  Initial Issues and Defects                                  ║
║  5.  Maintenance Assessment                                      ║
║  6.  Corrective Maintenance                                      ║
║  7.  Adaptive Maintenance                                        ║
║  8.  Perfective Maintenance                                      ║
║  9.  Waiting-list Enhancement                                    ║
║  10. Preventive Refactoring                                      ║
║  11. Impact Analysis                                             ║
║  12. Testing and Regression Results                              ║
║  13. Challenges and Lessons Learned                              ║
║  14. Individual Team Contributions                               ║
║  15. Conclusion and Future Recommendations                       ║
║                                                                  ║
║  Full report: M6_REPORT.md                                       ║
╚═══════════════════════════════════════════════════════════════════╝
```

---

## Slide 14: Live Demonstration

```
╔═══════════════════════════════════════════════════════════════════╗
║  LIVE DEMONSTRATION (M6 Part E)                                  ║
║                                                                  ║
║  URL: http://127.0.0.1:8000/                                     ║
║                                                                  ║
║  Demo Flow:                                                      ║
║  1. Home page – featured dishes, hero image                      ║
║  2. Menus – browse items with images                             ║
║  3. Sign up – create new account                                 ║
║  4. Login – authenticate                                         ║
║  5. Book Now – create booking (table available)                  ║
║  6. Book again (same slot) – no table → waiting list             ║
║  7. Profile – view bookings                                      ║
║  8. Cancel booking – POST required, confirmation page            ║
║  9. Waiting list – view entries, accept/decline offers           ║
║  10. Admin – access Django admin panel                           ║
║                                                                  ║
║  Tests: python manage.py test  →  68/68 PASS                     ║
╚═══════════════════════════════════════════════════════════════════╝
```

---

## Slide 15: Conclusion & Handover

```
╔═══════════════════════════════════════════════════════════════════╗
║  CONCLUSION & HANDOVER                                           ║
║                                                                  ║
║  ✅ All 9 critical defects resolved                              ║
║  ✅ Bootstrap 5.3 migration complete                             ║
║  ✅ Waiting list with OFFERED status flow                        ║
║  ✅ Preventive refactoring (services.py)                         ║
║  ✅ 68/68 tests passing (100%)                                   ║
║  ✅ Complete documentation                                       ║
║  ✅ No unresolved critical defects                               ║
║                                                                  ║
║  Status: READY FOR PRODUCTION HANDOVER                           ║
║                                                                  ║
║  Future Recommendations:                                         ║
║  • Email verification                                            ║
║  • Waiting list notifications                                    ║
║  • Payment integration                                           ║
║  • REST API                                                      ║
║                                                                  ║
║  Thank You!                                                      ║
╚══════════════════════════════════════════════════════════════════╝
```

---

## Presentation Notes

**Total Duration:** 10–15 minutes  
**Slides:** 15  
**Demo Environment:** http://127.0.0.1:8000/  
**Test Command:** `python manage.py test`  
**All Deliverables:** Available in the repository root as .md files
