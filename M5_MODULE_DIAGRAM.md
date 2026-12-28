# MODULE DIAGRAM – Restaurant Booking App (M5)

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         Django Project: restaurant_booking              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  ┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐   │
│  │   website app   │     │   bookings app  │     │   allauth (3rd) │   │
│  │                 │     │                 │     │                 │   │
│  │ • views         │     │ • views.py      │     │ • Login         │   │
│  │ • models        │     │ • models.py     │     │ • Signup        │   │
│  │   - WebsiteImage│     │   - Booking     │     │ • Logout        │   │
│  │   - MenuPost    │     │   - Table       │     │ • Password      │   │
│  │ • templates     │     │   - WaitingList │     │   Reset         │   │
│  │   - base.html   │     │ • services.py   │     │                 │   │
│  │   - home.html   │     │ • urls.py       │     │                 │   │
│  │   - about_us... │     │   - create      │     │                 │   │
│  │                 │     │   - update      │     │                 │   │
│  │                 │     │   - cancel      │     │                 │   │   │
│  │                 │     │   - join_wait...│     │                 │   │
│  │                 │     │   - accept_off..│     │                 │   │
│  │                 │     │   - leave_wait..│     │                 │   │
│  │                 │     │   - waiting_list│     │                 │   │
│  └─────────────────┘     │ • tests/        │     └─────────────────┘   │
│                          │   - test_wait...│                           │
│                          │   - test_edge_c.│                           │
│                          └─────────────────┘                           │
│                                    │                                    │
│                                    ▼                                    │
│                          ┌─────────────────┐                            │
│                          │   SQLite DB     │                            │
│                          │                 │                            │
│                          │ • bookings_booking│                         │
│                          │ • bookings_table  │                         │
│                          │ • bookings_waitinglist│                     │
│                          │ • auth_user       │                         │
│                          └─────────────────┘                            │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

## Waiting List Flow Diagram

```
User requests booking
        │
        ▼
┌───────────────┐
│ Table available?│──── No ────┐
└───────────────┘              │
        │ Yes                  ▼
        ▼              ┌───────────────┐
Create Booking      │ Join Waiting    │
(status=pending)    │ List            │
        │           │ (status=waiting)│
        ▼           └───────────────┘
Booking confirmed          │
                           │ Seat freed (cancellation)
                           │
                           ▼
                   ┌───────────────┐
                   │ process_seat_ │
                   │ _freed()      │
                   │ (FIFO order)  │
                   └───────────────┘
                           │
                           ▼
                   ┌───────────────┐
                   │ First eligible│
                   │ waiting user? │
                   └───────────────┘
                          /   \
                       Yes /     \ No
                        /       \
                       ▼         ▼
              ┌─────────────┐  ┌─────────────┐
              │ Set status  │  │ No transfer │
              │ = 'offered' │  │ (stays waiting)│
              └─────────────┘  └─────────────┘
                           │
                           ▼
                   ┌───────────────┐
                   │ User accepts? │
                   └───────────────┘
                          /   \
                       Yes /     \ No (decline/leave)
                        /       \
                       ▼         ▼
              ┌─────────────┐  ┌─────────────┐
              │ Create      │  │ Set status  │
              │ Booking     │  │ = 'cancelled' │
              │ (pending)   │  └─────────────┘
              │ Entry →     │
              │ 'fulfilled' │
              └─────────────┘
```

## Status State Machine

```
┌─────────┐      seat freed      ┌──────────┐      user accepts     ┌──────────┐
│ waiting │ ───────────────────> │ offered  │ ────────────────────> │ fulfilled│
└─────────┘                      └──────────┘                       └──────────┘
      │                               │                                      │
      │ user leaves/declines          │ user leaves/declines                 │
      ▼                               ▼                                      │
┌─────────┐                      ┌──────────┐                               │
│cancelled│◄──────────────────── │cancelled │───────────────────────────────┘
└─────────┘                      └──────────┘

Booking statuses:
pending <-> confirmed <-> cancelled
      ▲
      │ accept_offer() creates Booking
      └─────────────────────────────┘
```
