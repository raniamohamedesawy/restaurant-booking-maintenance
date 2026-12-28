# GIT CONTRIBUTION HISTORY
## Restaurant Booking App

---

## Repository Information

- **Repository:** `restaurant_booking`
- **Branches:** `master`, `m1-baseline`, `m2-assessment`, `m3-corrective`, `m4-adaptive-perfective`, `m5-waiting-list-preventive`
- **Current Branch:** `m4-adaptive-perfective` (with M5 and M6 changes uncommitted)
- **Total Commits:** 30+

---

## Commit History (Most Recent First)

| Commit | Message | Milestone | Type |
|--------|---------|-----------|------|
| a0adb13 | [M4][DOCS] README Bootstrap 5.3 + MS4 adaptive/perfective note | M4 | Documentation |
| 3b79dcd | [M4][EVIDENCE] M4 test/collectstatic/Docker-build/Docker-test outputs | M4 | Evidence |
| 8d05105 | [M4][DOCS] M4-adaptive-perfective.md + maintenance log M4-AD-01/M4-PF-01 | M4 | Documentation |
| 7fb5eac | [M4][TEST] add booking_list Bootstrap5 renames test | M4 | Testing |
| 7a844ff | [M4][ADAPTIVE-BOOTSTRAP5] booking_list BS5 renames: thead-dark->table-dark | M4 | Adaptive |
| b12a6a2 | [M4][TEST] M4 adaptive+perfective tests + regression smoke | M4 | Testing |
| 42df1fb | [M4][PERFECTIVE-HOME-UI] hero fallback + alt + overlay CSS; empty-state | M4 | Perfective |
| ee4a1a7 | [M4][ADAPTIVE-CSS] reconcile undefined --color-*; readable contrast | M4 | Adaptive |
| 28f342e | [M4][ADAPTIVE-BOOTSTRAP5] Bootstrap 4.5.2 -> 5.3.3 | M4 | Adaptive |
| feb2641 | [M3][DEF-13] Update log verification status and align DEF-01 severity | M3 | Corrective |
| d3efcf5 | [M3] Update report with hashes and Docker results | M3 | Documentation |
| b3238b9 | [M3][DEF-13] Docker: run collectstatic at build | M3 | Corrective |
| b03a840 | Revert "[M3] Severity: all corrective defects -> high" | M3 | Corrective |
| fdd3386 | [M3] Severity: all corrective defects -> high | M3 | Corrective |
| cc79ce3 | [M3] Severity: DEF-01 -> high | M3 | Corrective |
| 4dcd382 | [M3] Defect reports + updated maintenance log + complete MS3 package | M3 | Corrective |
| 9f8aefa | [M3][DEF-03] Cancellation requires POST + CSRF | M3 | Corrective |
| c0f9435 | [M3][DEF-02] Require number_of_guests >= 1 | M3 | Corrective |
| 3842758 | [M3][DEF-01] Fix broken test_form_missing_required_fields | M3 | Corrective |
| 1d3683c | [M2] Add complete consolidated Milestone 2 package | M2 | Assessment |
| bb305b1 | [M2] Correct request count (16) | M2 | Assessment |
| 0dcf8d7 | [M2] Maintenance assessment + planning | M2 | Assessment |
| 5348b6c | [M1] Remove MS1 deliverables checklist section | M1 | Baseline |
| b573e80 | [M1] Solo contributor; confirmed restaurant-booking system with professor | M1 | Baseline |
| 44e9ee4 | [M1] Add baseline documentation and evidence | M1 | Baseline |
| 5c8b338 | Setup: add Docker configuration | Setup | Infrastructure |
| 7f36414 | Baseline: original unmodified system | M1 | Baseline |

---

## Contribution Summary by Milestone

| Milestone | Commits | Focus Area |
|-----------|---------|------------|
| M1 – Baseline | 6 | Project setup, baseline documentation |
| M2 – Assessment | 3 | Maintenance assessment, planning |
| M3 – Corrective | 9 | Defect fixes (DEF-01 through DEF-16) |
| M4 – Adaptive/Perfective | 9 | Bootstrap 5 migration, UI improvements, tests |
| M5 – Waiting List/Preventive | — | Waiting list enhancement, preventive refactoring, edge case tests |
| M6 – QA/Handover | — | Final regression suite, documentation, defect assessment, final report |

---

## Contribution by Type

| Type | Count | Description |
|------|-------|-------------|
| Baseline | 6 | Project setup and initial documentation |
| Assessment | 3 | Maintenance assessment and planning |
| Corrective | 9 | Bug fixes and defect resolution |
| Adaptive | 4 | Bootstrap 5 migration, browser compatibility |
| Perfective | 3 | UI/UX improvements, home page enhancements |
| Testing | 3 | Test suites (M4 regression, M5 edge cases, M6 regression) |
| Documentation | 5 | Maintenance logs, reports, guides |
| Infrastructure | 1 | Docker configuration |

---

## Solo Contributor

This project was developed by a **single contributor**. All commits, testing, documentation, and maintenance were performed by one developer.

**Note:** No team collaboration was involved; all work is attributed to the solo developer.

---

## Uncommitted Changes (M5 + M6)

The following changes are present in the working directory but not yet committed:

### Modified Files:
- `bookings/admin.py`
- `bookings/models.py`
- `bookings/templates/bookings/booking_list.html`
- `bookings/urls.py`
- `bookings/views.py`
- `docs/maintenance/M3-FULL-corrective-maintenance.md`
- `docs/maintenance/M4-adaptive-perfective.md`
- `docs/maintenance/MAINTENANCE_LOG.md`
- `static/css/fixes.css`
- `static/js/scripts.js`
- `website/forms.py`
- `website/templates/base.html`
- `website/templates/website/about_us.html`
- `website/templates/website/home.html`
- `website/templates/website/menu_detail.html`
- `website/templates/website/menu_list.html`
- `website/views.py`

### New Files:
- `M4_MAINTENANCE_DOCUMENTATION.md`
- `M5_MAINTENANCE_LOG.md`
- `M5_MODULE_DIAGRAM.md`
- `M6_DEFECT_ASSESSMENT.md`
- `M6_INSTALLATION_GUIDE.md`
- `M6_MAINTENANCE_HISTORY.md`
- `M6_REPORT.md`
- `M6_PRESENTATION.md`
- `M6_TESTING_DOCUMENTATION.md`
- `M6_USER_GUIDE.md`
- `bookings/migrations/0005_alter_booking_table.py`
- `bookings/migrations/0006_waitinglist_and_more.py`
- `bookings/migrations/0007_alter_booking_table.py`
- `bookings/services.py`
- `bookings/templates/bookings/waiting_list.html`
- `bookings/tests/test_m6_regression.py`
- `bookings/tests/test_waiting_list.py`
- `bookings/tests/test_waiting_list_edge_cases.py`
- `regression_tests.py`
- `static/website/images/about/`
- `static/website/images/booking/`
- `static/website/images/gallery/`
- `static/website/images/hero/`
- `static/website/images/menu/`

---

## Recommended Release Tag

Create a release tag for the M6 handover:

```bash
git add -A
git commit -m "[M6] Final QA and handover - complete documentation and regression suite"
git tag v1.0.0-release
git push origin v1.0.0-release
```
