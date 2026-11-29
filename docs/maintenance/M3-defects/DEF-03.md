# DEF-03 — `cancel_booking` triggered by GET without CSRF (M3 Corrective, security)

- **Category:** corrective (security) · **Severity:** high · **Owner:** Rania Mohamed Esawy · **Status:** fixed / verified · **Commit:** `[M3][DEF-03]`
- **MS2 link:** verified (code + `Cancel` GET link + screenshot; no POST/CSRF check).

## Pre-existing defect (reproduce)
**Before:** `bookings/views.py::cancel_booking` cancelled on **any** HTTP method; `bookings/urls.py` `path('cancel/<int:pk>/', ...)`; `booking_list.html` used `<a href="{% url 'cancel_booking' ... %}">Cancel</a>`. A logged-in user opening `/bookings/cancel/<pk>/` (link, bookmark, **CSRF-able GET**) cancelled the booking with **no POST + no CSRF token**. `@login_required` + own-only `get_object_or_404(..., user=request.user)` present but **no method check**. **Test-first:** `test_cancel_booking_get_does_not_cancel` **failed before, OK after.** **Evidence `evidence/M3-DEF-03-before.txt`, `M3-DEF-03-after.txt`.**

## Root cause
State-changing cancellation performed on **GET** + no `request.method == 'POST'` gate; CSRF not required on a safe-method request; `<a>` trigger.

## Expected behavior
**GET no longer cancels** (renders confirmation); **POST + CSRF token** required to cancel; **`@login_required`** + **own-bookings only (404)**; redirect on success.

## Changed files
- `bookings/views.py::cancel_booking`: `if request.method=='POST': cancel+save+redirect('profile')`; else `render(...booking_cancel_confirm.html...)`; no cancellation on GET; **no change to `@login_required`/`get_object_or_404(..., user=request.user)`.** 
- `bookings/templates/bookings/booking_cancel_confirm.html` (**new**: confirmation + `<form method="post">{% csrf_token %}`). 
- `bookings/templates/bookings/booking_list.html`: `<a>` → `<form method="post" ...>{% csrf_token %}<button>Cancel</button></form>`. 
- `bookings/tests/test_views.py`. 

## Focused test + regression (added)
`test_cancel_booking_get_does_not_cancel`, `test_cancel_booking_post_cancels`, `test_cancel_booking_requires_csrf` (**403** without token, `Client(enforce_csrf_checks=True)`), `test_cancel_booking_non_owner_404`, `test_cancel_booking_requires_login`. `python manage.py test bookings.tests.test_views` **7 OK**; full **19 OK**. 

## Honest note
Verified at unit level + CSRF test; **not** a live external CSRF exploit. `@login_required` + own-only preserved. **DEF-05** (cancelled→pending on edit) + **DEF-15** (cancelled actions shown) are **separate** (not claimed fixed here).
