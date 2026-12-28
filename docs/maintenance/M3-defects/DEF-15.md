# DEF-15 — Cancelled booking still shows Cancel/Edit actions (M3 Corrective + Perfective)

- **Category:** perfective/corrective · **Severity:** low · **Owner:** Rania Mohamed Esawy · **Status:** fixed / verified · **Commit:** `[M3][DEF-15]`
- **MS2 link:** triaged in `MAINTENANCE_LOG.md`; verified reproduced in MS2 (screenshot + code).

## Pre-existing defect (reproduce)

**Steps:**
1. Log in as a user who has a cancelled booking.
2. Go to `/profile/` (My Bookings).
3. Check the Actions column for the cancelled booking.

**Before:** Cancelled bookings showed **Edit** and **Cancel** buttons. Clicking Edit on a cancelled booking would reset its status from `cancelled` → `pending`.
**After:** Cancelled bookings show only a "Cancelled" label — no Edit/Cancel actions. Attempting to edit a cancelled booking via URL is blocked with error message:
> "Cannot edit a cancelled booking."

## Root cause

- `bookings.views.update_booking` unconditionally set `booking.status = 'pending'` after every edit, regardless of current status.
- `booking_list.html` rendered Edit/Cancel buttons for all bookings including cancelled ones.

## Expected behavior

- A cancelled booking cannot be edited (blocked with clear error, redirected to booking list).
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

- `python manage.py test` → **41 tests OK** (no regression).
- Manual verification: cancelled booking Edit blocked; active booking Edit still works; Cancel for active booking still works; cancelled shows no actions.

## Scope / honest note

No schema change. No migration. No URL change. No break to signup/login/cancel/create flows.