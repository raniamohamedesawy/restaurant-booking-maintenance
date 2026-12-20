# DEF-07 — Booking.table OneToOne + never assigned (M3 Corrective + Design)

- **Category:** corrective + design · **Severity:** high · **Owner:** Rania Mohamed Esawy · **Status:** fixed / verified · **Commit:** `[M3][DEF-07]`
- **MS2 link:** triaged in `MAINTENANCE_LOG.md`; verified reproduced in MS2 (code review + screenshots).

## Pre-existing defect (reproduce)

**Steps:**
1. Log in as a registered user.
2. Create a booking via `/bookings/create/`.
3. View the booking in `/profile/` (My Bookings).
4. Check the "Table Number" column.

**Before:** `table` was `OneToOneField` (a table could only ever be linked to one booking in the entire system) and was **never assigned** in `create_booking` → always showed `N/A`. This made it impossible to reuse a table for different time slots and provided no foundation for waiting-list capacity logic.
**After:** `table` is now `ForeignKey` (allows multiple bookings per table at different times) and is automatically assigned to an available table with sufficient capacity when creating/updating a booking.

## Root cause

- `bookings.models.Booking.table` was defined as `OneToOneField` with `on_delete=CASCADE` — overly restrictive for a restaurant where one table serves many bookings over time.
- `bookings.views.create_booking` never set `booking.table`.

## Expected behavior

- `table` is `ForeignKey` so a table can host multiple bookings at different times.
- `table` is auto-assigned on booking creation/update based on capacity and availability.

## Changed files

- `bookings/models.py`:
  ```python
  # Before:
  table = models.OneToOneField(
      'Table', on_delete=models.CASCADE, null=True, blank=True)
  # After:
  table = models.ForeignKey(
      'Table', on_delete=models.SET_NULL, null=True, blank=True)
  ```
- `bookings/migrations/0005_alter_booking_table.py` — migration for the field change.
- `bookings/views.py` (`create_booking` and `update_booking`):
  - Auto-selects available table: `Table.objects.filter(capacity__gte=number_of_guests).exclude(bookings__booking_datetime=booking_datetime).first()`
  - Assigns `booking.table = available_table` before saving.

## Focused test + regression

- `python manage.py makemigrations --check --dry-run bookings` → **no changes** (migration is complete).
- `python manage.py test` → **28 tests OK** (no regression).
- Migration `0005` applied successfully: `Applying bookings.0005_alter_booking_table... OK`.

## Scope / honest note

Works with DEF-06 (capacity/availability check). Provides foundation for DEF-16 (Waiting List). No break to existing flows.