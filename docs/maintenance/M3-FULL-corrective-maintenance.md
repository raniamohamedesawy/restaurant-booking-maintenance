# Milestone 3 — Corrective Maintenance — COMPLETE PACKAGE

**Project:** Software Maintenance — Restaurant Booking App · **Solo contributor:** Rania Mohamed Esawy · **System:** restaurant booking · **Due:** end of Week 6 · **Goal:** *Fix documented defects without breaking existing behavior.* · **Date:** 2026-11-30 · **Branch:** `m3-corrective` · AI-assisted, **evidence-verified**, nothing claimed done without running it.

**App changes in MS3** (corrective only; nothing else broken): **DEF-01** test fix; **DEF-02** `number_of_guests ≥ 1` + DB CHECK + migration `0004`; **DEF-03** cancel `POST`+CSRF + confirmation + `@login_required` + own-only. **No user DB mutated** (tests use test-DB; **no `migrate` run on `db.sqlite3`**; run `python manage.py migrate` to apply `0004`). `TESTING (1).md` **untouched**; no secrets; `[M3][DEF-xx]`; setup separate.

## Milestone 3 requirements (verbatim) & status

### Required work
- **Reproduce and document at least three pre-existing defects.** → **Done: DEF-01 + DEF-02 + DEF-03** (test-first + MS2 verified; before evidence).
- **For each defect: record steps to reproduce, root cause, changed files and expected behavior.** → **Done** in each defect report.
- **Implement and commit fixes in traceable increments.** → **Done**: separate commits `[M3][DEF-01]`, `[M3][DEF-02]`, `[M3][DEF-03]`.
- **Execute focused tests and a basic regression check for affected features.** → **Done**: focused + `bookings` suite + **full `python manage.py test`**; affected: booking form, `booking`, `profile`, cancel, login-protected.
- **Update maintenance log and attach before/after evidence.** → **Done**: `MAINTENANCE_LOG.md` + `evidence/M3-*` + `M3-defects/`.

### What to submit
- **Working corrected software and commits linked to defect IDs.** → working software + `[M3][DEF-xx]`. 
- **Three defect reports with before/after evidence.** → `M3-defects/DEF-01.md`, `DEF-02.md`, `DEF-03.md` + `evidence/`. 
- **Test results and updated maintenance log.** → **`evidence/M3-after-all-tests.txt` (19 OK)** + `M3-DEF-*` + **`MAINTENANCE_LOG.md` updated**.

## Baseline vs after
| | Before (MS3 start) | After |
|---|---|---|
| `python manage.py test` (local Python 3.11) | **13 tests, 1 FAIL** (DEF-01) | **19 tests, OK** (13 original −1 fixed +6 new: DEF-02 form + DEF-03 ×5) |
| `manage.py test bookings.tests.test_forms` | DEF-01 FAIL | OK |
| `BookingForm number_of_guests=0` | **VALID** | **invalid** (`MinValueValidator(1)` + `clean` + DB CHECK; `-1` already invalid; no capacity → DEF-06/07 MS5) |
| `GET /bookings/cancel/<pk>/` | **cancels** (no POST/CSRF) | **no cancel; confirmation page**; **POST+CSRF cancels**; `@login_required`+own-only 404 kept |
| `booking_date=2099` (not in MS3 fix set) | VALID | unchanged (**DEF-04**, optional MS3+) |

**Honest:** local Python 3.11 green; **Docker Python 3.10 baseline had DEF-13** (`failures=1, errors=2`, no `collectstatic`) — **DEF-13 not fixed in this PR** (scheduled; my changes don't worsen it; recommend `RUN python manage.py collectstatic --noinput`); full `manage.py test` local green; no app behavior beyond the 3 fixes; **DEF-05/DEF-04/DEF-06/DEF-07/DEF-11/DEF-13 not claimed**.

---

## Full regression + verification (actually run)
- `python manage.py test` → **Ran 19 tests — OK.** `python manage.py test bookings` → OK. `python manage.py test bookings.tests.test_forms` → OK. `python manage.py test bookings.tests.test_views` → 7 OK. `manage.py makemigrations --check --dry-run bookings` → **no changes**. 
- **`evidence/M3-before-all-tests.txt`, `M3-after-all-tests.txt`, `M3-DEF-01-{before,after}`, `M3-DEF-02-{before,after,regression-bookings}`, `M3-DEF-03-{before,after}`, `M3-DEF-01-after`.** 
- **No DB mutation** of user `db.sqlite3`; tests use a test DB + migrations. 

---

## Defect reports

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


---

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


---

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
