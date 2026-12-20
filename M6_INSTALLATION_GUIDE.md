# INSTALLATION AND SETUP GUIDE
## Restaurant Booking App

---

## 1. Prerequisites

- Python 3.11+
- pip (Python package manager)
- Git
- Virtual environment (recommended: `venv`)

---

## 2. Clone the Repository

```bash
git clone https://github.com/Bear81/restaurant_booking.git
cd restaurant_booking
git checkout m5-waiting-list-preventive  # or the release branch
```

---

## 3. Create and Activate Virtual Environment

### Windows (PowerShell):
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Windows (Command Prompt):
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

### macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Environment Configuration

Create a file named `env.py` in the project root (next to `manage.py`):

```python
import os

os.environ["SECRET_KEY"] = "your-secret-key-here"
os.environ["DEBUG"] = "1"  # Set to "0" in production
os.environ["DATABASE_URL"] = "sqlite:///db.sqlite3"  # Or PostgreSQL URL for production
```

> **Note:** `env.py` is gitignored and must be created locally. It is not included in the repository.

---

## 6. Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## 7. Create Superuser (for Admin Access)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin username, email, and password.

---

## 8. Collect Static Files (Production Only)

If deploying to production:

```bash
python manage.py collectstatic
```

---

## 9. Run the Development Server

```bash
python manage.py runserver
```

The application will be available at: **http://127.0.0.1:8000/**

---

## 10. Run the Test Suite

```bash
python manage.py test
```

Expected: All tests pass (68 tests as of M6).

---

## 11. Production Deployment (Heroku)

1. Create a Heroku app and link the GitHub repository.
2. Set Config Vars in Heroku:
   - `SECRET_KEY`
   - `DATABASE_URL` (PostgreSQL)
   - `DEBUG=0`
   - `ALLOWED_HOSTS=.herokuapp.com,localhost,127.0.0.1`
   - `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET` (for media storage)
3. Deploy via GitHub → Heroku.
4. Run migrations on Heroku:
   ```bash
   heroku run python manage.py migrate
   ```

---

## 12. Project Structure

```
restaurant_booking/
├── manage.py
├── env.py                          # Local environment variables (gitignored)
├── requirements.txt
├── requirements-dev.txt
├── runtime.txt
├── Dockerfile
├── docker-compose.yml
├── Procfile
├── .gitignore
├── db.sqlite3                      # Local development database
├── restaurant_booking/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── ...
├── bookings/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py                   # Booking, Table, WaitingList
│   ├── services.py                 # M5: Shared table-availability logic
│   ├── urls.py
│   ├── views.py                    # Booking CRUD + Waiting List views
│   ├── migrations/
│   └── templates/bookings/
│       ├── booking_form.html
│       ├── booking_list.html
│       ├── booking_cancel_confirm.html
│       └── waiting_list.html
│   └── tests/
│       ├── test_forms.py
│       ├── test_m4_home_ui.py
│       ├── test_m6_regression.py   # M6: Final regression suite
│       ├── test_models.py
│       ├── test_urls.py
│       ├── test_views.py
│       ├── test_waiting_list.py
│       └── test_waiting_list_edge_cases.py  # M5: Edge cases
├── website/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py                    # BookingForm
│   ├── models.py                   # RestaurantInfo, WebsiteImage, MenuPost
│   ├── urls.py
│   ├── views.py
│   └── templates/website/
│       ├── base.html
│       ├── home.html
│       ├── about_us.html
│       ├── contact_us.html
│       ├── menu_list.html
│       ├── menu_detail.html
│       └── profile.html
├── templates/account/              # Allauth authentication templates
│   ├── login.html
│   ├── signup.html
│   └── ...
├── static/
│   ├── css/
│   │   ├── style.css
│   │   └── fixes.css               # M4: Bootstrap 5.3 + custom fixes
│   ├── js/
│   │   └── scripts.js              # M4: Active nav + back-to-top
│   └── website/images/
│       ├── about/
│       ├── booking/
│       ├── gallery/
│       ├── hero/
│       └── menu/
├── docs/
│   └── maintenance/
├── M4_MAINTENANCE_DOCUMENTATION.md
├── M5_MAINTENANCE_LOG.md
├── M5_MODULE_DIAGRAM.md
├── M6_DEFECT_ASSESSMENT.md
├── M6_REPORT.md                    # M6: Final report
├── M6_PRESENTATION.md              # M6: Presentation slides
└── README.md
```

---

## 13. Troubleshooting

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError: No module named 'django'` | Activate virtual environment and run `pip install -r requirements.txt` |
| `django.core.exceptions.ImproperlyConfigured: Requested SECRET_KEY` | Create `env.py` with `SECRET_KEY` variable |
| `no such table: ...` | Run `python manage.py migrate` |
| Static files not loading in production | Run `python manage.py collectstatic` and ensure WhiteNoise middleware is enabled |
| CSRF verification failed | Ensure `{% csrf_token %}` is in all POST forms |

---
