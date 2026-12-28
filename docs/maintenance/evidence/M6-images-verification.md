# M6 — Image Rendering Verification (MS6 vs Baseline)

**Date:** 2026-12-21
**Purpose:** Prove that every image added across the milestones is actually served by the final version (MS6) and that the original version (M1 baseline) still shows broken images.

---

## 1. Environment

| Version | Branch | URL | Docker project |
|---------|--------|-----|----------------|
| MS6 (after all changes) | `m6-final-qa` | http://localhost:8000 | `restaurant_booking-main` |
| M1 Baseline (before changes) | `m1-baseline` | http://localhost:8001 | `baseline` |

Both run at the same time from **separate directories**:

- MS6 → `C:\Projects\restaurant_booking-main\restaurant_booking-main`
- Baseline → `C:\Projects\restaurant_booking-main\wt-baseline` (git worktree of `m1-baseline`)

## 2. Root cause of the "images disappeared" symptom

`docker-compose.yml` binds the project directory into the container:

```yaml
volumes:
  - .:/app
```

Both containers were started from the **same host directory**. When the directory was switched to the `m1-baseline` branch, *both* containers started serving baseline code, and the `static/website/images/` tree (added in M3/M4) no longer existed → every image returned 404.

**Fix:** each version now runs from its own directory (main folder = MS6, git worktree = baseline), so the bind mount of one container can no longer overwrite the other.

## 3. Method

1. Read all 21 image paths referenced by `WebsiteImage` records in `db.sqlite3`.
2. Request each path with HTTP on both ports and record the status code.
3. Load the four main pages in a browser and capture screenshots + the network log.

Full per-file output: `M6-images-http-check.txt`.

## 4. Results

| Check | MS6 (8000) | Baseline (8001) |
|-------|-----------|-----------------|
| Image URLs returning 200 | **21 / 21** | 0 / 21 |
| Image URLs returning 404 | 0 | **21 / 21** |
| Favicons (`.ico`, `.png`, manifest) | 4 / 4 (200) | — |
| Page `/` | 200 | 200 |
| Page `/menus/` | 200 | 200 |
| Page `/about-us/` | 200 | 200 |
| Page `/book-now/` | 200 | 200 |
| Image requests failing in browser network log | **0** | 7 on the home page |

Only `404` in the MS6 container log is `/health`, which is a monitoring probe, not a site asset.

### Image groups verified on MS6

| Group | Files | Status |
|-------|-------|--------|
| Hero | 1 | 200 |
| Menu / featured dishes | 6 | 200 |
| About (history + 3 team members) | 4 | 200 |
| Gallery | 9 | 200 |
| Booking background | 1 | 200 |

## 5. Screenshots

| File | Content |
|------|---------|
| `M1-images-before-home.jpg` | Baseline home page — hero and featured dishes render as broken images (`alt` text only) |
| `M6-images-01-home.jpg` | MS6 home page — hero image and 6 featured dishes with photos |
| `M6-images-02-menus.jpg` | MS6 menus page — dish cards with photos |
| `M6-images-03-about.jpg` | MS6 about page — history background and team photos |
| `M6-images-04-book-now.jpg` | MS6 booking page |

## 6. Conclusion

All images added during the project are present and served correctly by MS6 (`21/21` HTTP 200, zero failed image requests in the browser). The baseline still reproduces the original defect (`0/21`), which confirms the comparison is valid and the fix is effective.
