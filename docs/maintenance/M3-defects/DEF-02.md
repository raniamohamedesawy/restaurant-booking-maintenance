# DEF-02 — `number_of_guests` accepts 0 / large values + no min (M3 Corrective)

- **Category:** corrective · **Severity:** high · **Owner:** Rania Mohamed Esawy · **Status:** fixed / verified (≥1); capacity/double-booking = separate DEF-06/DEF-07 scheduled MS5 · **Commit:** `[M3][DEF-02]`
- **MS2 link:** verified reproduced in MS2 (`evidence/M2-exploratory-verification.txt`).

## Pre-existing defect (reproduce)
**Before (MS2 exploratory + test-first MS3):** `BookingForm` with `number_of_guests=0` → **`is_valid()==True`**; `number_of_guests=9999` → **VALID**; `-1` → invalid (`>=0` from `PositiveIntegerField`); **no `Table.capacity` check**; `Booking.objects.create(number_of_guests=0)` would insert (Django doesn't run validators on raw `.save()`).
**Test-first MS3:** added `test_form_rejects_zero_guests`; **before fix `FAILED`, after `OK`.** **Evidence `evidence/M3-DEF-02-before.txt`, `M3-DEF-02-after.txt`.**
**Root:** `bookings.models.Booking.number_of_guests = PositiveIntegerField()` (allows **0**, no validator); no form min; **no DB CHECK**.

## Steps to reproduce (before)
Logged-in user submits create booking with `number_of_guests=0` (and/or a huge number) → accepted/saved. (MS2 standalone `BookingForm` check; test-first.)

## Root cause
`PositiveIntegerField` rejects negatives at DB but **not 0**; `BookingForm` didn't enforce a minimum; model had no validator; no DB constraint; (capacity unchecked; `table` not assigned in `create_booking` — DEF-07).

## Expected behavior
**`number_of_guests` ≥ 1.** `0`, negative → form/model invalid; DB rejects `<1`. Other validation + features unaffected.

## Changed files
- `bookings/models.py`: `number_of_guests = PositiveIntegerField(validators=[MinValueValidator(1)])`; `class Meta: constraints=[CheckConstraint(check=Q(number_of_guests__gte=1), name='booking_guests_min_1')]`. 
- `website/forms.py`: `clean_number_of_guests` → `ValidationError("Number of guests must be at least 1.")` if `<1`. 
- `bookings/migrations/0004_alter_booking_number_of_guests_and_more.py` (`AlterField` + `CreateConstraint`). 
- `bookings/tests/test_forms.py` (`test_form_rejects_zero_guests`). 

## Migration note (honest)
**No migration was applied to the user's `db.sqlite3`.** Run `python manage.py migrate` (or `docker compose up`, which migrates) to apply `0004`. **Tests build a test DB and apply migrations automatically.** Existing rows have `number_of_guests ≥ 1`; no break. `makemigrations --check` → no changes. 

## Focused test + regression
form `test_form_rejects_zero_guests` **OK**; `python manage.py test bookings` **OK**; full `python manage.py test` **19 OK**. **Evidence.** 

## Scope / honest note
Full **`Table.capacity`** enforcement + **no-double-booking** + **`table` assignment/`OneToOne`→FK** = **DEF-06 / DEF-07** (scheduled **MS5** + impact `M2-impact-analysis.md`), **NOT claimed fixed in DEF-02**. Also no max-guests business limit (no documented max; only `≥1`).
