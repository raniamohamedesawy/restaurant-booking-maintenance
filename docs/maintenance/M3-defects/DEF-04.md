# DEF-04 — No upper bound on booking date (M3 Corrective)

- **Category:** corrective · **Severity:** medium · **Owner:** Rania Mohamed Esawy · **Status:** fixed / verified · **Commit:** `[M3][DEF-04]`
- **MS2 link:** triaged in `MAINTENANCE_LOG.md`; verified reproduced in MS2 (`2099` VALID; past rejected).

## Pre-existing defect (reproduce)

**Steps:**
1. Log in as a registered user.
2. Go to `/bookings/create/`.
3. Select a booking date far in the future (e.g. `2099-01-01`).
4. Select a valid time and number of guests.
5. Submit the form.

**Before:** `2099-01-01` was **VALID** — the form accepted it with no upper bound.
**After:** The form rejects dates more than `MAX_BOOKING_DAYS` (180 days) in advance with the error:
> "Booking cannot be more than 180 days in advance."

## Root cause

`website.forms.BookingForm.clean()` only checked `booking_datetime < timezone.now()` (past rejection) but had **no upper bound** check on how far in the future a booking could be made.

## Expected behavior

Booking dates must be within a reasonable horizon (180 days). Dates beyond that → form invalid with clear error message.

## Changed files

- `website/forms.py`:
  - Added module-level constant `MAX_BOOKING_DAYS = 180`.
  - Added upper-bound check in `clean()`:
    ```python
    max_booking_datetime = timezone.now() + timedelta(days=MAX_BOOKING_DAYS)
    if booking_datetime > max_booking_datetime:
        self.add_error(
            'booking_date',
            f"Booking cannot be more than {MAX_BOOKING_DAYS} days in advance."
        )
    ```

## Focused test + regression

- `python manage.py test` → **28 tests OK** (no regression).
- Manual verification: past date rejected, future valid date accepted, far-future date (e.g. 2099) rejected with error.

## Scope / honest note

No schema change. No migration. No URL change. No break to existing login/cancel/booking flows.