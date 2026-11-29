# Milestone 2 — Waiting List: Acceptance Criteria (draft for MS5)

**Status:** **acceptance criteria defined in MS2; implementation NOT started** (scheduled **MS5**, Weeks 9–10). **Solo.** Restaurant mapping (not course/student). Depends on **DEF-06/DEF-07** (capacity + `table` FK + assignment). 

## Scope
A registered user can **join a waiting list** when **no table is available** (matching capacity at the requested date/time), is notified in order, and is moved to a confirmed booking when a seat becomes available, with **no duplicates**. (Guide: "course full"→here **no available table**; "course registration/withdrawal"→**create/cancel booking**; `WaitingList(user, booking_datetime/date+time, number_of_guests, created_at, status)`.)

## Acceptance criteria

### Joining
- AC1. Only **authenticated** users can join (`@login_required`); anonymous → redirect to login. 
- AC2. Join allowed **only when no table is available** (no free table with `capacity ≥ number_of_guests` at that `booking_datetime`); if a table **is** available, user books directly (not added to waiting list). 
- AC3. **Validation:** `number_of_guests ≥ 1`, **`number_of_guests ≤ capacity`** of some table, **booking_datetime in the future**, **booking_time within restaurant hours**, valid fields. Invalid → error, **not** added. 
- AC4. **No duplicate:** same user + same `booking_datetime`/slot + same party → cannot have **two** active waiting-list entries; repeat attempt → no duplicate (idempotent). 
- AC5. Entry created with `status` (e.g. `waiting`), `created_at`, `user`, `booking_datetime`, `number_of_guests`. 

### Ordering
- AC6. **FIFO** by `created_at`. 
- AC7. **First-eligible ordering:** the **first waiting user who is eligible** for the freed seat (party size fits freed capacity + still valid time + still waiting) is selected; skipped non-eligible users don't block; later users can't jump ahead. 

### Seat becomes available
A table frees up when a **booking is cancelled/withdrawn** or a **table/capacity is added**:
- AC8. **First-eligible** waiting user is converted to a **confirmed/pending booking** on a suitable table; status updated (`waiting → offered/confirmed`); **clear status message** + notification; removed/updated in waiting list. 
- AC9. **No seat freed → no transfer.** Nothing changes when no eligible seat. 
- AC10. A freed seat is **not given to a non-eligible** user (too-large party, expired time, duplicate, inactive). 
- AC11. The newly-created booking respects **no-double-booking + capacity** (DEF-06) and **`table` FK** (DEF-07). 

### Leaving / invalid
- AC12. User can **leave/withdraw** from waiting list; own entry only (`user=request.user`); non-owner → 404. 
- AC13. **Invalid user / action** (e.g. joining when a table exists, duplicate, invalid input, acting on others' entries, re-triggering transfer) → **error, no state corruption**; `@login_required`. 
- AC14. **Withdrawal of the original booking** + **cancelled** interplay handled; cancelled entries removed/updated. 

### Edge cases (must test, MS5)
- **full course/slot** (no table), **withdrawal** frees seat, **duplicate request**, **empty waiting list**, **invalid user/action**, **capacity fit** (party size), **ordering/FIFO + first-eligible**, **no seat freed**, **table added later**, **already-confirmed** vs **waiting**, **not-logged-in**, **non-owner**, **invalid booking_time**, **past**. 

### Constraints
- **No break to existing behavior:** create/edit/cancel booking, **login + logout**, **signup + withdrawal (cancel)**, **admin**, **menu**, **`@login_required` + own-only (404)**, **CSRF**, existing `Booking` status flow; `manage.py test` **green**; **`@transaction.atomic` + no race** for seat-freed transfer (concurrency); **schema migration** for `WaitingList`; **admin** registration; **docs + maintenance log** updated. 
- **MS2 delivers only these acceptance criteria + planning**; no code in MS2.
