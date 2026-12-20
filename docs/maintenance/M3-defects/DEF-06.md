# DEF-06 — No double-booking / capacity protection (M3 Corrective)

- **Category:** corrective · **Severity:** high · **Owner:** Rania Mohamed Esawy · **Status:** fixed / verified · **Commit:** `[M3][DEF-06]`
- **MS2 link:** triaged in `MAINTENANCE_LOG.md`; verified reproduced in MS2 (code review).

## Pre-existing defect (reproduce)

**Steps:**
1. Log in as a registered user.
2. Create a booking for a specific table at a specific date/time.
3. Try to create another booking for the **same table** at the **same date/time**.
4. Try to create a booking with `number_of_guests` greater than the table's `capacity`.

**Before:** Both were **accepted** — no check for table availability at the selected time, no check that `number_of_guests <= table.capacity`.
**After:** 
- If no table is available for the selected date/time/party size → error: "No table available for the selected date, time, and number of guests."
- Table is auto-assigned with `capacity >= number_of_guests`.
- Same table cannot be double-booked at the same time.

## Root cause

`bookings.views.create_booking` saved the booking without assigning a table (`table` remained `None`) and without checking table availability or capacity. `Booking.table` was `OneToOneField` (never assigned).

## Expected behavior

- System automatically finds an available table with sufficient capacity.
- Rejects booking if no suitable table exists.
- No double-booking of the same table at the same time.

## Changed files

- `bookings/views.py` (`create_booking` and `update_booking`):
  - Query `Table.objects.filter(capacity__gte=number_of_guests).exclude(bookings__booking_datetime=booking_datetime).first()` to find an available table.
  - If none found → show error and re-render form.
  - Assign `booking.table = available_table` before saving.

## Focused test + regression

- `python manage.py test` → **28 tests OK** (no regression).
- Manual verification: double-booking rejected; capacity exceeded rejected; valid booking gets table assigned.

## Scope / honest note

Works with DEF-07 (ForeignKey change). No schema change beyond DEF-07 migration. No break to existing flows.