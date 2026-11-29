# Milestone 2 — Prioritized Work Plan (Weeks 5–12) + MS3/MS4 focus

**Solo contributor:** Rania Mohamed Esawy · **system stays operational** · **nothing in MS2 changes app code** · **regression testing every milestone** · **commits linked to DEF ids** · setup commits separate from fix commits. Builds on MS1 + this MS2 inventory.

## Prioritization (real defects first; highest severity + safe + high-confidence first)
1. **DEF-01** broken test → make suite green (corrective, medium, trivial, evidence=test run). 
2. **DEF-03** cancel via GET no CSRF → POST + CSRF (corrective **security**, high). 
3. **DEF-02** `number_of_guests` 0/large + no capacity → `MinValueValidator(1)` + capacity + migration (corrective, high). 
4. **DEF-13** Docker `collectstatic` → green in container (corrective operational, high). 
5. **DEF-05 / DEF-15** cancelled reset + actions shown (corrective medium → perfective low). 
6. **DEF-04** no max date (corrective medium). 
7. **DEF-06 / DEF-07** capacity/double-booking + `table` OneToOne/never-assigned (corrective high; **foundation for DEF-16**; schema; pair with MS5). 
8. **MS4 adaptive** + **MS4 perfective**. 
9. **DEF-16 waiting list** (MS5). 10. **preventive** (DEF-08/10/11 + shared validation + tests + docs). 11. low **DEF-09** contact, **DEF-12** license (confirm). 

## Now (after MS1+MS2) → **MS3 (Corrective, end Week 6)** 
branch `m3-corrective`. **Reproduce → root cause → fix → focused test + basic regression → `[M3][DEF-xx]` → update log.** **Minimum 3; recommended 4:**
- **DEF-01** (`bookings/tests/test_forms.py`; correct test; `[M3][DEF-01]`). 
- **DEF-03** (`bookings/views.py`,`bookings/urls.py`,`booking_list.html`; POST+CSRF; `[M3][DEF-03]`). 
- **DEF-02** (`bookings/models.py`,`website/forms.py`,migration,tests; `[M3][DEF-02]`). 
- **DEF-13** (`Dockerfile`,`.dockerignore`,docs; `collectstatic`; Docker test green; `[M3][DEF-13]`). 
Optional: DEF-05, DEF-04, DEF-11. **regression local + Docker; full suite green.**

## **MS4 (Adaptive + Perfective, end Week 8)** 
branch `m4-adaptive-perfective`. **≥1 adaptive + ≥1 perfective; rationale + documented user need + evidence; test modified workflows + **registration (signup) + withdrawal (cancel) + login** still work; docs + log.**
- **Adaptive (recommended): Bootstrap 4.5.2→5.x** (or minimal responsive; stretch Python/Django upgrade separately). 
- **Perfective (recommended): booking search/filter + clearer status/cancel + hide actions on cancelled + empty-state.** 
- **regression: full `manage.py test` + login + cancel + signup + admin + menu + booking + responsive.**

## Week-by-week (Weeks 5–12; solo; two-week submissions)
| Weeks | Milestone | Focus |
|---|---|---|
| **5–6** | **MS3 Corrective** | DEF-01/03/02/13 (+05/04/11); reproduce; fix; tests; regression; log; `[M3][DEF-xx]`; tag `m3`; **end Week 6** |
| **7–8** | **MS4 Adaptive+Perfective** | adaptive (Bootstrap/responsive or runtime); perfective; rationale; tests; **registration+withdrawal+login**; docs+log; tag `m4`; **end Week 8** |
| **9–10** | **MS5 Waiting List + Preventive** (not requested here; planned) | DEF-06/07 + **DEF-16**; `WaitingList`; FIFO/first-eligible; no duplicate; seat-freed transfer; validation+ACL; edge cases; **preventive** (shared validation, split views, `print`/dead, tests); `M2-waiting-list-acceptance.md`; tag `m5`; **end Week 10** |
| **11–12** | **MS6 QA + Handover** (not requested here; planned) | documented **regression suite** (login, search, registration, withdrawal, waiting list, admin); final docs + `M1` update; maintenance history; contribution; **10–15 min demo + final report**; **release tag**; **end Week 12** |

## Definition of done per change (every milestone)
reproduce + evidence → root cause → **minimal** change preserving behavior/features → **focused test + basic regression** → **no other feature breaks (esp. signup/login/cancel/booking/admin)** → **maintenance log updated + before/after** → **commit `[M<n>][DEF-xx]`, separate setup** → **pushed + tag + summary + revision** → **known unresolved defects documented** → **`TESTING (1).md` untouched + no secrets + don't `git add .`**.
