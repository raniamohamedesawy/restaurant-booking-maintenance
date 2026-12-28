# Restaurant Booking App

A full-stack Django web application for managing restaurant reservations.

---

## Project Overview

The Restaurant Booking App allows users to:

- Create an account and log in securely.
- Make, update, and cancel bookings.
- View current bookings in a responsive table.
- Browse the restaurant menu.

Site owners can:

- Manage bookings in the Django admin.
- Moderate menu items.
- Control booking confirmation and table allocation.

---

## UX / Design

### Strategy

The app was designed for:

- **Customers** who want a quick way to reserve tables online.
- **Restaurant staff** who need a reliable admin interface.

### Scope

- Core booking CRUD functionality.
- Authentication with Django Allauth.
- Responsive design for mobile-first use.

### Structure

Navigation is consistent across all pages:

- Home
- Menu
- Bookings (Profile)
- Login / Logout / Signup

### Surface

- **Colours**: Neutral background with an orange accent (#e09f3e) for CTAs.
- **Typography**: Bootstrap defaults (clean and readable).
- **Accessibility**: High-contrast buttons, semantic HTML.

---

## Features (Original Application)

These are features from the original Bear81/restaurant_booking project:

- **Authentication**: signup, login, logout.
- **Bookings CRUD**:
  - Create booking (date/time validation).
  - View bookings table.
  - Update booking (status resets to pending).
  - Cancel booking.
- **Menu browsing** with Back button on detail pages.
- **Profile welcome message** with logged-in user's name.
- **Sticky footer** on all pages.

---

## My Maintenance Work (M1–M6)

Corrective defects fixed:

- **DEF-01**: Fixed broken `test_form_missing_required_fields` — test was asserting non-existent `user`/`booking_datetime` keys.
- **DEF-02**: Added `MinValueValidator(1)`, `CheckConstraint booking_guests_min_1`, and `clean_number_of_guests` form validation — prevents 0/large guests.
- **DEF-03**: Changed `cancel_booking` from GET to POST + CSRF; added confirmation template.
- **DEF-06**: Added `find_available_table()` service with capacity + datetime checks — no double-booking, capacity respected. `[bookings/services.py]`
- **DEF-07**: Changed `table` from `OneToOneField` to `ForeignKey` on `Booking` model + auto-assignment in `create_booking`. `[bookings/models.py]`
- **DEF-11**: Fixed naive datetime in form `clean()` — made timezone-aware with `USE_TZ`. `[website/forms.py]`
- **DEF-13**: Added `RUN python manage.py collectstatic --noinput` to Dockerfile.

Adaptive (M4):

- Bootstrap 4.5.2 → 5.3.3: `data-toggle` → `data-bs-toggle`, `data-target` → `data-bs-target`, `thead-dark` → `table-dark`, jQuery/Popper removed.
- CSS variables, responsive fixes, card/empty-state improvements.

Waiting List + Preventive (M5):

- New `WaitingList` model (user, booking_datetime, number_of_guests, status, created_at, unique constraint).
- Services module: `find_available_table()`, `promote_first_eligible_waiting_user()`, `accept_offer()`.
- New views: `join_waiting_list`, `accept_waiting_offer`, `leave_waiting_list`, `waiting_list_view`.
- `booking_cancel_confirm.html` uses POST + CSRF (DEF-03 carry-forward).
- Edit cancelled bookings blocked; `status='pending'` reset only for active bookings.

Final QA (M6):

- Image rendering verification evidence.
- DOCS_INDEX.md, maintenance history, user guide, presentation.

---

## Data Model

The main model is **Booking** with fields:

- `user`
- `booking_datetime`
- `number_of_guests`
- `status`
- `table`
- `special_requests`

Relationships:

- One User → Many Bookings.
- Bookings may be linked to Tables.

---

## Agile Methodology

The project was managed using Agile principles:

- User stories captured in GitHub Projects.
- Tasks moved across _To Do → In Progress → Review → Done_.
- Iterative development with frequent testing.

---

## Testing

### Automated Test Results (68 tests)

After running `python manage.py collectstatic --noinput`, the full test suite passes:

```
Ran 68 tests in 45s
OK
```

The previous 3 test failures + 6 errors (WaitingList entries not created when tables are occupied) were resolved by a single test-data change: using a fixed timezone-aware `future_datetime = tomorrow at 19:00` instead of `now + 1 hour` which depended on test-run clock time.

### Manual Testing

Each feature was manually tested following the same structure as the original project.

---

## Known Limitations (Verified in Code)

- No `LICENSE` file in the repo; upstream `license: null` reported by GitHub. No license is invented.
- `DATABASE_URL` with SQLite + `ssl_require=True` causes `TypeError: 'sslmode' is an invalid keyword argument` — documented: do not set `DATABASE_URL` for SQLite.
- Test suite was previously flaky depending on clock time; fixed by using `tomorrow at 19:00`.

---

## Screenshot Guidelines

Use Chrome DevTools or a screenshot tool to capture pages for documentation. No real personal data appears in these pages; all data is test / sample data.

Pages that are **anonymous-visible** (no login required):

- **Home page** (`/`): hero image, menus, footer
- **Menu list** (`/menus/`): dish cards, categories
- **Menu detail** (`/menus/<pk>/`): dish description, back button
- **Book now** (`/book-now/`): booking form

Pages that require **login** (authenticated users only):

- **My bookings** (`/profile/`): after login, shows user's bookings
- **Waiting list** (`/bookings/waiting-list/`): after login, shows waiting list entries (if any)
- **Cancel booking** (`/bookings/cancel/<pk>/`): after login, POST + CSRF required

Use `Cmd+Shift+3` (macOS) or `Win+Shift+S` (Windows) for screenshots. All displayed data is test/sample data.

---

## Technologies Used

- Django 4.2 / 5.x
- Bootstrap 5.3 (adaptive upgrade from 4.5.2)
- PostgreSQL (Heroku) / SQLite (dev)
- Cloudinary (media storage)
- Django Allauth (auth)
- Django Summernote (content editor)
- Heroku (deployment)
- Docker (production, with `collectstatic` in Dockerfile)

---

## Local Deployment

1. Clone repo:
   ```bash
   git clone https://github.com/raniamohamedesawy/restaurant-booking-maintenance.git
   cd restaurant-booking-maintenance
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run migrations:
   ```bash
   python manage.py migrate
   ```
4. Run collectstatic:
   ```bash
   python manage.py collectstatic --noinput
   ```
5. Run server:
   ```bash
   python manage.py runserver
   ```

### Heroku Deployment

1. Create Heroku app & link GitHub repo.
2. Set Config Vars:
   - `SECRET_KEY`
   - `DATABASE_URL`
   - `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET`
   - `DEBUG=0`
   - `ALLOWED_HOSTS=.herokuapp.com,localhost,127.0.0.1`
3. Deploy via GitHub → Heroku.
4. Run migrations on Heroku:
   ```bash
   heroku run python manage.py migrate
   ```

---

## Credits

- Original app: Bear81/restaurant_booking (Portfolio Project #4 - Django Code Institute course; no license file).
- Maintenance: Rania Mohamed Esawy (solo contributor).
- Bootstrap docs for layout.
- Cloudinary for media hosting.
- Code Institute course material.
- Stack Overflow & Django docs for bug fixes.
- Favicon assets from [favicon.io](https://favicon.io/).

---

## Acknowledgements

Thanks to Code Institute mentors, assessors, and peers for support during development.
