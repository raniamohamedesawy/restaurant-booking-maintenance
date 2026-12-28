# DEF-05 — Editing a cancelled booking resets status→pending (M3 Corrective)

- **Category:** corrective · **Severity:** medium · **Owner:** Rania Mohamed Esawy · **Status:** fixed / verified · **Commit:** `[M3][DEF-05]`
- **MS2 link:** triaged in `MAINTENANCE_LOG.md`; verified reproduced in MS2 (code + screenshots).

## Pre-existing defect (reproduce)

**Steps:**
1. Log in as a user who has a cancelled booking.
2. Go to `/profile/` (My Bookings).
3. Click **Edit** on the cancelled booking.
4. Change any field (e.g. number of guests) and submit.
5. Check the booking status.

**Before:** After editing, the booking status was reset from `cancelled` → `pending`. Cancelled bookings still showed Edit/Cancel buttons.
**After:** Editing a cancelled booking is blocked with error message:
> "Cannot edit a cancelled booking."
Cancelled bookings show only a "Cancelled" label — no Edit/Cancel actions.

## Root cause

`bookings.views.update_booking` unconditionally set `booking.status = 'pending'` after every edit, regardless of the current status. Additionally, `booking_list.html` rendered Edit/Cancel buttons for all bookings including cancelled ones.

## Expected behavior

- A cancelled booking cannot be edited (blocked with clear error).
- Edit/Cancel actions are hidden for cancelled bookings in the UI.

## Changed files

- `bookings/views.py` (`update_booking`):
  ```python
  # DEF-05: Prevent editing a cancelled booking (do not reset to pending)
  if booking.status == 'cancelled':
      messages.error(request, "Cannot edit a cancelled booking.")
      return redirect('booking_list')
  ```
- `bookings/templates/bookings/booking_list.html`:
  ```html
  {% if booking.status != 'cancelled' %}
    <a href="{% url 'update_booking' booking.pk %}" ...>Edit</a>
    <form ...>Cancel</form>
  {% else %}
    <span class="text-muted">Cancelled</span>
  {% endif %}
  ```

## Focused test + regression

- `python manage.py test` → **28 tests OK** (no regression).
- Manual verification: cancelled booking Edit blocked; active booking Edit still works; Cancel for active booking still works; cancelled shows no actions.

## Scope / honest note

No schema change. No migration. No URL change. No break to signup/login/cancel/create flows.