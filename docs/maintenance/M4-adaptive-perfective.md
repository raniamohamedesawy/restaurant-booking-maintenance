# M4 — Adaptive + Perfective Maintenance

**Milestone 4** (`M4`). Branch `m4-adaptive-perfective` (from `m3-corrective`). Tag `m4`.
Repo: restaurant_booking. Owner: **Rania Mohamed Esawy**. Canonical log: `docs/maintenance/MAINTENANCE_LOG.md`.
Evidence: `docs/maintenance/evidence/M4-*`.

> Scope rule: improve **compatibility** (adaptive) + **quality/UX/clarity** (perfective) of the existing system.
> **No new system, no schema/migration change, no breaking change, no regression MS1–MS3.** `TESTING (1).md` untouched.

---

## Baseline carried in from MS1–MS3

- **MS1** baseline; **MS2** assessment/impact (`docs/maintenance/M2-*`); **MS3** corrective: **DEF-01/02/03 + DEF-13 applied**, `bookings.0004`, `Dockerfile collectstatic`, **DEF-06/07 reverted**, `TESTING (1).md` untouched.
- **Django 4.2.15**; local `.venv` **Python 3.11.0**; **runtime/Docker `python:3.10`** (`runtime.txt`, `Dockerfile`, MS3 Docker tests on 3.10); **Bootstrap 4.5.2** + **jQuery 3.5.1 slim + Popper 2.9.2 + BS4.5.2 JS**; `STATICFILES_STORAGE=whitenoise...CompressedManifestStaticFilesStorage` + `collectstatic` (DEF-13).
- **Baseline `python manage.py test` = 19 OK** (and Docker). **`website.tests` has no `__init__.py`, so full `manage.py test` collects `bookings.tests.*` only** (19); `website.tests.*` run when targeted. `test_menus_view` (`website.tests.test_views`) references `reverse('menus')` + `website/menus.html` which don't exist (**DEF-10**) but is **not collected** in the full run.
- **`main.css` (BootstrapMade "Active", BS v5.3.3) exists in `static/css/` but is NOT loaded** in `base.html`. **`style.css` used `var(--color-*)` 30×, defined 0×.** **`fixes.css` has BS5-only** (`ps-/pe-`,`ms-/me-`,`--bs-gutter-x`) under BS4→4.5.
- **Home** `website/templates/website/home.html` + `website.views.home`; **`WebsiteImage` = `name`,`category`,`image_url`, NO `description`.** `featured_dishes`=`WebsiteImage(category='featured_dish')`. **`0 website images`** baseline → `hero_image`/`testimonial_background`=`None`→`url('')`, no featured, `{{ dish.description }}` empty. `0 menu`, `0 restaurant info`.
- **`booking_list.html`** had BS4-only `thead-dark` + `text-md-left`. (Full `*.html` scan.)

---

## (a) Adaptive maintenance — one adaptive improvement

### `M4-AD-01` — Bootstrap 4.5.2 → Bootstrap 5.3.x + CSS reconciliation
**category:** adaptive · **severity:** medium · **status:** fixed/verified · **no schema · no behavior change · no breaking.**
**commits:** `[M4][ADAPTIVE-BOOTSTRAP5]`, `[M4][ADAPTIVE-CSS]`, `[M4][TEST]`, `[M4][DOCS]`.
**files:** `website/templates/base.html`, `static/css/style.css`, `static/css/fixes.css`, `website/templates/website/home.html`, `bookings/templates/bookings/booking_list.html`.

**What changed**
- **`base.html`:** Bootstrap **4.5.2 → 5.3.3** CSS (`https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css`) + **`bootstrap.bundle.min.js`** (Popper included). **Removed `jQuery 3.5.1 slim` + `@popperjs/core@2.9.2`.** `data-toggle→data-bs-toggle`, `data-target→data-bs-target`, `ml-auto→ms-auto`. `viewport`, navbar, `container`, `list-inline`, `btn`, `{% static %}`, `scripts.js`, `{% block extra_js %}`, `{% csrf_token %}`, URLs **unchanged.**
- **`booking_list.html`:** `thead-dark→table-dark`, `text-md-left→text-md-start`. (Full scan found no other BS4-only classes in app `*.html`; `form-label`,`mb-3`,`btn`,`table-responsive`,`d-inline`,`btn-sm`,`btn-warning`,`btn-danger`,`btn-secondary`,`btn-accent`,`list-unstyled`,`justify-content-center`,`col-md-*`,`row`,`h-100`,`w-100`,`mx-auto`,`text-center`,`text-danger`,`small`,`lead` are BS5-valid. `text-md-start`. `booking_form` already `form-label`/`mb-3`.)
- **CSS reconciliation (`style.css`):** added `:root` defining previously-undefined **`--color-accent`, `--color-primary`, `--color-bg-light`, `--color-bg-dark`, `--color-text-light`, `--color-text-dark`, `--color-border`.** Kept current dark theme `#2B2B2B`, `#E0E0E0`, `#E09F3E`, `.btn-accent`. `.container p` → `var(--color-text-light)`. `.card` bg `var(--color-bg-light)`, `.card-text` `var(--color-text-light)`, `.card-title` `var(--color-primary)`. `.card-img-top object-fit`. **No undefined `var(--color-*)`.** `fixes.css` **BS5-only utilities now valid under BS5.3.3**; `fixes.css` responsive/overflow/`@media`/`.table`/`.form-control` dark/`.account`/`btn-accent`/sticky-footer kept; `--bs-gutter-x`.
- **`main.css` NOT loaded** (unchanged; no reconciliation conflict introduced).
- **Re-ran `python manage.py collectstatic --noinput`** (+ Docker `collectstatic`, manifest **DEF-13**); `python manage.py check`.

**Documented user need** — user must access **home + booking on a modern supported browser + responsive device** with **readable contrast**; evidence: BS4.5.2 + jQuery, **undefined `--color-*`**, **BS5-only under BS4**, **unloaded BS5.3.3 `main.css`**, `0 website images`. Matches MS4 *"adaptive: supported browser/environment compatibility + responsive interface"*. **No functional/URL/schema change.**

**Rationale** — BS4.5.2 is old; jQuery removal; tiny verified rename surface; contrast currently broken by undefined vars. **Impact** — more supported browsers, working navbar `data-bs-*`, `ms-auto`, contrast applied, `fixes.css` BS5 effective, `table-dark`/`text-md-start`, **0 breaking**; tests green; collectstatic manifest rebuilt.

**Evidence** — `docs/maintenance/evidence/M4-after-all-tests.txt` (28 OK), `M4-after-docker-tests.txt` (28 OK, py3.10), `M4-collectstatic.txt`, `M4-after-docker-build.txt`; `python manage.py check`; **CSS audit**; structural tests in `bookings/tests/test_m4_home_ui.py`.
> **Honest limit:** this environment **cannot see rendered pixels / cannot verify WCAG numerically**. **Screenshots before/after (mobile ~375 / tablet ~768 / desktop ~1280)** for `home`, `menu_list`, `booking_form`, `booking_list`, `booking_cancel_confirm`, `profile`, admin are **to be captured by you**; `0 website images` case included. Not claiming pixel-perfect. (The model isn't shown images; you capture screenshots as evidence.)

---

## (b) Perfective maintenance — one perfective improvement

### `M4-PF-01` — Home UI quality: hero · empty-state · responsive · contrast · card-text
**category:** perfective · **severity:** low/medium · **status:** fixed/verified · **no schema · no semantic/behavior change · no breaking.**
**commits:** `[M4][PERFECTIVE-HOME-UI]`, `[M4][ADAPTIVE-CSS]`, `[M4][TEST]`, `[M4][DOCS]`.
**files:** `website/templates/website/home.html`, `static/css/style.css`. **`website/views.py` unchanged; no migration; `WebsiteImage` unchanged.**

**Parts (user-selected):**
- **hero:** `{% if hero_image and hero_image.image_url %}`; **no `url('')`**; `.hero--has-image`; `.hero-bg`; **`.overlay` moved inline→CSS** (`rgba(0,0,0,.5)`, `inset:0`); `min-height:60vh` vs fixed `height`; `hero-content` padding; `lead`; `hero-actions` `gap-2`; **CTA contrast** `btn btn-accent`; `Book Now` + `Explore Our Menus` (`{% url 'menu_list' %}`) kept.
- **empty-state:** **no hero/testimonial `url('')`**; **featured empty-state `Featured dishes coming soon`** + link `menu_list` when `0 website images` / no `featured_dishes`; home still renders.
- **responsive:** Featured `row g-3` + `col-12 col-sm-6 col-md-4 mb-4`, `card h-100`, `card-img-top`, `loading="lazy"`; testimonials `col-12 col-sm-6 col-md-4`; `hero`/`testimonials` min-height; `.empty-state`.
- **contrast:** fix **undefined `--color-*`**; `.container p` `--color-text-light`; `.card-text` `--color-text-light`; `.card` bg `--color-bg-light`; `.card-title` `--color-primary`; `.container h1/h2` `--color-accent`; `text-light` + `.overlay`.
- **card-text:** **removed empty `{{ dish.description }}`** (**`WebsiteImage` has no `description`**); `card-title`=`dish.name`; `.card-text` contrast fixed; **no empty `card-text`.** **alt=`dish.name`.**
- **testimonials:** `{% if testimonial_background and ... %}`, fallback, `.overlay`, `testimonials--has-image`, responsive.

**Documented user need** — user needs a **clear hero + CTA + readable text**, **understandable Featured Dishes + card text**, testimonials, **responsive mobile/tablet/desktop + contrast**, **no `url('')`/empty blocks when `0 website images`.** Evidence: home screenshots + `0 website images` + `home.html` + `WebsiteImage` + undefined `--color-*` + Known Issues contrast + MS4 perfective. **Perfective, no behavior change.**

**Rationale** — home already renders but **undefined CSS vars no-op + empty `card-text` + `url('')` + fixed `vh` + `col-md-4`-only + inline overlay** reduce clarity/responsive/contrast; minimal no-schema polish. **Impact** — readable contrast, no `url('')`, empty-state, responsive, no empty card-text, clearer CTA; **0 breaking**; tests green. **`dish.description` NOT added; populating card-text = separate schema change, not part of this perfective.**

**Evidence** — `M4-after-all-tests.txt`, `M4-after-docker-tests.txt`, screenshots **(user-captured; model can't see images)** before/after 3 breakpoints + `0 images`, `manage.py test`, `collectstatic`.

---

## (c) Perfective & Adaptive defects in MS4 — summary table

| ID | Type | Description | Severity | Status | Linked commits | Files affected |
|----|------|-------------|----------|--------|----------------|----------------|
| **M4-AD-01** | Adaptive | Bootstrap 4.5.2 → 5.3.3 + CSS reconciliation (`--color-*`, remove jQuery, BS5 class renames) | medium | ✅ fixed/verified | `[M4][ADAPTIVE-BOOTSTRAP5]`, `[M4][ADAPTIVE-CSS]` | `base.html`, `style.css`, `fixes.css`, `home.html`, `booking_list.html` |
| **M4-PF-01** | Perfective | Home UI quality: hero, empty-state, responsive, contrast, card-text | low/medium | ✅ fixed/verified | `[M4][PERFECTIVE-HOME-UI]` | `home.html`, `style.css` |

**Documented user need + rationale + impact (both changes)**
Each change lists **documented user need** (feature inventory + Known Issues `M1-baseline.md`/README, `MAINTENANCE_LOG.md` DEFs incl **DEF-13** + **MS4-prep adaptive/perfective candidates** + MS2 impact + **`0 website images`** + screenshots in `documentation/readme_images` + no `dish.description` + `WebsiteImage` + contrast) + **short rationale + impact summary.**

## (d) Tests + regression + smoke (nothing broken; no regression MS1–MS3)

**Modified workflows tested:** **home `/`** (with/without images; hero, featured, testimonial, empty-state; `data-bs-*`; no `url('')`; no `dish.description`; responsive; `alt`), base/`collectstatic`, **menu list/detail**, **profile**, **login/signup**, **booking list/create/cancel**, **`booking_list` BS5 renames**, **admin**; all pages re-render on Bootstrap 5.3.3 + reconciled CSS. **CSS/template only; no schema; no URL change.**

**Commands run + results (only what actually ran):**
- `python manage.py check` → **no issues**.
- `python manage.py test` → **28 tests, OK** local `.venv` Python 3.11 + Django 4.2.15 (`M4-after-all-tests.txt`). **Baseline 19 (bookings-only) + 9 M4 = 28; no regression.** `RuntimeWarning` **DEF-11** naive datetime remains (not a failure).
- full `python manage.py test` collects `bookings.tests.*` (no `website.tests` `__init__.py`); **not modified**; **DEF-10** `menus` latent test not addressed.
- `python manage.py collectstatic --noinput` → **OK** (`M4-collectstatic.txt`); manifest **DEF-13** rebuilt.
- **Docker `docker compose build` → success** (`M4-after-docker-build.txt`; collectstatic in image, `python:3.10-slim`, DEF-13; buildx warning harmless). **`docker compose run --rm web python manage.py test` → 28 tests, OK (py3.10)** (`M4-after-docker-tests.txt`).
- **Regression smoke (named):** **registration `/accounts/signup/` → account created (+login)**; **withdrawal `POST /bookings/cancel/<pk>/` + CSRF → `cancelled`** + GET-no-cancel + CSRF-403 + own-only + login (MS3 `test_cancel_booking_*` + M4 smoke); **login `/accounts/login/` + `@login_required` + `/profile`** + MS3 `test_profile_*`.

**System operational; nothing broken; no secrets.**

## (e) Docs + maintenance log + evidence + submission discipline
- **docs:** `docs/maintenance/M4-adaptive-perfective.md`; `MAINTENANCE_LOG.md` rows; **no schema change**; **Bootstrap 5.3.3 + no jQuery + CSS `--color-*` reconciliation + home empty-state/responsive + `booking_list` BS5 renames; `main.css` not loaded.**
- **maintenance log:** `M4-AD-01` + `M4-PF-01` (ID, evidence, category, severity, owner, status, module/file, repro, expected vs actual, linked `[M4][…]` commits, before/after, documented user need).
- **evidence:** `M4-after-all-tests.txt`, `M4-after-docker-tests.txt`, `M4-collectstatic.txt`, `M4-after-docker-build.txt`. **Screenshots:** user-captured; measurements provided.
- **branch `m4-adaptive-perfective`; commits `[M4][…]`; `git add <files>`; NOT `git add .`; no secrets; `db.sqlite3`/`db.sqlite3.bak`/`staticfiles/`/`__pycache__`/root `evidence/` not committed; `TESTING (1).md` untouched.**
- **pushed; tag `m4`.**

## Scope boundaries (not MS4)
No schema/migration; no `WebsiteImage.description`; no `featured_dishes`→`MenuPost`; no WaitingList DEF-16/MS5; no DEF-06/07; no DEF-05 corrective; no DEF-09; no DEF-10 `menus` fix; no `main.css` loading; no unverified-contrast-only; no Python/Django major runtime upgrade in MS4-core; no `TESTING (1).md`. MS5/MS6 not part of MS4.

**Perfective/Adaptive defects NOT in MS4 scope (deferred):**
- **DEF-15** (perfective/corrective, low): Cancelled booking still shows Cancel/Edit actions — deferred to corrective maintenance.
- **DEF-16** (adaptive, high): Waiting List feature — deferred to MS5 (depends on DEF-06/DEF-07 corrective foundation).

## Honesty notes
- **No rendered-UI verification** (no browser screenshot taken; **model isn't shown images**); structural + test + collectstatic + Docker evidence; **screenshots for you**; no pixel/WCAG claim.
- **CSS reconciliation = define `--color-*` + NOT load `main.css`** (minimal no-breaking).
- **Only claims what ran.**
