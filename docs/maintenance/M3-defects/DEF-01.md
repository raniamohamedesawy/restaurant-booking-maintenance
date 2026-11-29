# DEF-01 — Broken test `test_form_missing_required_fields` (M3 Corrective)

- **Category:** corrective (test defect) · **Severity:** medium · **Owner:** Rania Mohamed Esawy · **Status:** fixed / verified · **Commit:** `[M3][DEF-01]`
- **MS2 link:** triaged in `MAINTENANCE_LOG.md`; verified `manage.py test` red.

## Pre-existing defect (reproduce)
**Steps:** `python manage.py test bookings.tests.test_forms` (no app change).
**Before:** `FAILED (failures=1)` — `AssertionError: 'user' not found in {'number_of_guests': ['This field is required.'], 'booking_date': ['This field is required.'], 'booking_time': ['This field is required.']}`. **Evidence `evidence/M3-DEF-01-before.txt`.** Baseline full suite `evidence/M3-before-all-tests.txt`.

## Root cause
`bookings/tests/test_forms.py::test_form_missing_required_fields` asserted error keys `user` and `booking_datetime`. `website.forms.BookingForm`:
- has **no `user` field** (the view `bookings.views.create_booking` sets `booking.user = request.user`; `user` isn't in `Meta.fields`), and
- produces **no `booking_datetime` *error* key** — `booking_datetime` is only *added to `cleaned_data`* in `clean()` when `booking_date`+`booking_time` are present and valid; on empty `data={}` the actual required-error keys are `number_of_guests`, `booking_date`, `booking_time`.
The test was simply wrong. **Application behavior was already correct.**

## Expected behavior
On `BookingForm(data={})`: `is_valid()==False`; errors on `number_of_guests`, `booking_date`, `booking_time`; **not** on `user`/`booking_datetime`.

## Changed files
- `bookings/tests/test_forms.py` (corrected assertions + `assertNotIn('user'...)`/`assertNotIn('booking_datetime'...)`; comment explains why test was wrong). **No application code changed.**

## Fix openly
Per maintenance discipline, the **test** was at fault; fixed openly + documented; **app behavior unchanged**; not "making the test pass without fixing" — the test now checks the *real* contract.

## Focused test + regression
`python manage.py test bookings.tests.test_forms` → **OK**. Full `python manage.py test` → **19 tests OK**. **After evidence `evidence/M3-DEF-01-after.txt`, `evidence/M3-after-all-tests.txt`.**
