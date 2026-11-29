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
