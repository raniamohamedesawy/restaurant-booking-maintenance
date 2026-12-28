# Changelog

Maintenance of the original restaurant_booking application, by milestone.

## Unreleased
- Removed debug `print()` calls from the About Us view (DEF-08)

## M6: QA and handover
- Regression testing, documentation and image rendering evidence (`bd08e13`, `10ad4a0`, `5454f99`)
- Made waiting list tests independent of the current time (`633af2e`)
- Result: 68 tests pass

## M5: Waiting list and preventive maintenance (`b187be1`)
- Added a waiting list for fully booked times
- Enforced table capacity and prevented double booking (DEF-06)
- Allowed a table to have many bookings and assigned tables on booking (DEF-07)

## M4: Adaptive and perfective maintenance
- Upgraded Bootstrap 4.5.2 to 5.3.3 and removed jQuery and Popper (`28f342e`, `7a844ff`)
- Improved CSS contrast, cards, empty states and responsive layout (`ee4a1a7`, `42df1fb`)
- Added tests for the changes (`b12a6a2`, `7fb5eac`)

## M3: Corrective maintenance
- Fixed a broken form test (DEF-01, `3842758`)
- Required at least 1 guest per booking (DEF-02, `c0f9435`)
- Required POST with CSRF to cancel a booking (DEF-03, `9f8aefa`)
- Ran `collectstatic` in the Docker build (DEF-13, `b3238b9`)

## M2: Assessment and planning
- Logged and prioritized maintenance requests; no application code changes (`0dcf8d7`)

## M1: Baseline
- Documented the original system and added Docker configuration; no application code changes (`5c8b338`, `44e9ee4`)

