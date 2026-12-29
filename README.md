# Restaurant Booking App: Software Maintenance

A Django restaurant booking system that I maintained as a solo university project (Software Maintenance course).

## Original Project

Based on [restaurant_booking](https://github.com/Bear81/restaurant_booking) by [@Bear81](https://github.com/Bear81). I did not build the original application. My work is the maintenance described below. The original repository has no license file.

## Original Application Features

- Sign up, log in and log out
- Create, view, update and cancel table bookings
- Browse the restaurant menu
- Manage bookings and menu items in the Django admin

## My Maintenance Work

| Area | Work |
|---|---|
| Corrective | Fixed a broken form test, required at least 1 guest, enforced table capacity and prevented double booking, made cancellation require POST with CSRF, ran `collectstatic` in the Docker build |
| Adaptive | Upgraded Bootstrap 4.5.2 to 5.3.3 and removed jQuery and Popper |
| Perfective | Responsive fixes and improved cards and empty states |
| New feature | Waiting list that offers freed seats, which the user must accept |
| Preventive | Moved table availability logic into a shared service |
| QA and handover | Regression testing and documentation |

See [CHANGELOG.md](CHANGELOG.md) for the milestone log.

## Tech Stack

Python · Django · Bootstrap 5 · Docker

## Getting Started

Windows PowerShell:

```powershell
git clone https://github.com/raniamohamedesawy/restaurant-booking-maintenance.git
cd restaurant-booking-maintenance
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py runserver
```

Do not set `DATABASE_URL` when using the local SQLite database.

## Tests

```powershell
python manage.py collectstatic --noinput
python manage.py test
```

68 tests pass.

## Known Limitations

- No email verification
- No waiting list notifications or offer expiry
- No payments, table floor plan or public API
- Supports one restaurant only

## Author

Rania Mohamed Esawy