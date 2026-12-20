# 📚 DOCS INDEX – توثيق جميع المايلستونز (Milestones)

هذا الملف يوضح جميع ملفات التوثيق (DOCS) المتعلقة بكل milestone في المشروع، مصنفة حسب milestone، مع روابط مباشرة لكل ملف.

---

## 🗂️ الهيكل العام

```
docs/maintenance/
├── M1-baseline.md                          # M1: baseline documentation
├── M2-FULL-maintenance-assessment.md       # M2: maintenance assessment
├── M2-impact-analysis.md                   # M2: impact analysis
├── M2-maintenance-assessment.md            # M2: maintenance assessment
├── M2-test-cases.md                        # M2: test cases
├── M2-waiting-list-acceptance.md           # M2: waiting list acceptance
├── M2-work-plan.md                         # M2: work plan
├── M3-Evidence-Report.pdf                  # M3: evidence report (PDF)
├── M3-FULL-corrective-maintenance.md       # M3: full corrective maintenance
├── M4-adaptive-perfective.md               # M4: adaptive & perfective
├── MAINTENANCE_LOG.md                      # maintenance log
├── evidence/                               # evidence files (M1, M2, M3, M4)
│   ├── M1-*.txt / .png
│   ├── M2-*.txt
│   └── M3-*.txt / .png / .pdf
└── M3-defects/                             # M3 defect reports
    ├── DEF-01.md
    ├── DEF-02.md
    ├── DEF-03.md
    ├── DEF-04.md
    ├── DEF-05.md
    ├── DEF-06.md
    ├── DEF-07.md
    ├── DEF-15.md
    └── DEF-16.md
```

---

## M1 – Baseline (التأسيس)

| الملف | المسار | الوصف |
|-------|--------|-------|
| M1 Baseline | `docs/maintenance/M1-baseline.md` | توثيق أساس المشروع وإعداده الأولي |

**أدلة الأدلة (Evidence):**
| الملف | المسار | الوصف |
|-------|--------|-------|
| M1 Git | `docs/maintenance/evidence/M1-git.txt` | دليل Git لـ M1 |
| M1 Smoke | `docs/maintenance/evidence/M1-smoke.txt` | اختبار الدخان لـ M1 |
| M1 Tests | `docs/maintenance/evidence/M1-tests-local.txt` | نتائج الاختبارات المحلية لـ M1 |

---

## M2 – Assessment (التقييم)

| الملف | المسار | الوصف |
|-------|--------|-------|
| M2 Full Assessment | `docs/maintenance/M2-FULL-maintenance-assessment.md` | التقييم الكامل للصيانة |
| M2 Impact Analysis | `docs/maintenance/M2-impact-analysis.md` | تحليل الأثر |
| M2 Maintenance Assessment | `docs/maintenance/M2-maintenance-assessment.md` | تقييم الصيانة |
| M2 Test Cases | `docs/maintenance/M2-test-cases.md` | حالات الاختبار |
| M2 Waiting List Acceptance | `docs/maintenance/M2-waiting-list-acceptance.md` | معايير قبول قائمة الانتظار |
| M2 Work Plan | `docs/maintenance/M2-work-plan.md` | خطة العمل |

**أدلة الأدلة (Evidence):**
| الملف | المسار | الوصف |
|-------|--------|-------|
| M2 Exploratory | `docs/maintenance/evidence/M2-exploratory-verification.txt` | التحقق الاستكشافي لـ M2 |

---

## M3 – Corrective Maintenance (الصيانة التصحيحية)

| الملف | المسار | الوصف |
|-------|--------|-------|
| M3 Full Corrective | `docs/maintenance/M3-FULL-corrective-maintenance.md` | التوثيق الكامل للصيانة التصحيحية |
| M3 Evidence Report | `docs/maintenance/M3-Evidence-Report.pdf` | تقرير الأدلة (PDF) |
| Maintenance Log | `docs/maintenance/MAINTENANCE_LOG.md` | سجل الصيانة |

### تقارير العيوب (Defect Reports) – M3-defects/

| الملف | المسار | العيب |
|-------|--------|-------|
| DEF-01 | `docs/maintenance/M3-defects/DEF-01.md` | مشكلة datetime naive vs aware |
| DEF-02 | `docs/maintenance/M3-defects/DEF-02.md` | number_of_guests يسمح بالصفر |
| DEF-03 | `docs/maintenance/M3-defects/DEF-03.md` | GET request يلغي الحجز |
| DEF-04 | `docs/maintenance/M3-defects/DEF-04.md` | عدم وجود حد أقصى لتاريخ الحجز |
| DEF-05 | `docs/maintenance/M3-defects/DEF-05.md` | إمكانية تعديل الحجز الملغي |
| DEF-06 | `docs/maintenance/M3-defects/DEF-06.md` | عدم التحقق من توفر الطاولة |
| DEF-07 | `docs/maintenance/M3-defects/DEF-07.md` | عدم التحقق من توفر الطاولة (التكملة) |
| DEF-15 | `docs/maintenance/M3-defects/DEF-15.md` | عيب נוסף |
| DEF-16 | `docs/maintenance/M3-defects/DEF-16.md` | عدم ترقية مقعد قائمة الانتظار |

**أدلة الأدلة (Evidence) – M3:**
| الملف | المسار | الوصف |
|-------|--------|-------|
| M3 Before All Tests | `docs/maintenance/evidence/M3-before-all-tests.txt` | نتائج الاختبارات قبل الإصلاح |
| M3 After All Tests | `docs/maintenance/evidence/M3-after-all-tests.txt` | نتائج الاختبارات بعد الإصلاح |
| M3 DEF-01 Before/After | `docs/maintenance/evidence/M3-DEF-01-before.txt`, `M3-DEF-01-after.txt` | دليل إصلاح DEF-01 |
| M3 DEF-02 Before/After | `docs/maintenance/evidence/M3-DEF-02-before.txt`, `M3-DEF-02-after.txt` | دليل إصلاح DEF-02 |
| M3 DEF-03 Before/After | `docs/maintenance/evidence/M3-DEF-03-before.txt`, `M3-DEF-03-after.txt` | دليل إصلاح DEF-03 |
| M3 DEF-13 | `docs/maintenance/evidence/M3-DEF-13-staticfiles-untracked.png` | دليل FIX للملفات الثابتة |

---

## M4 – Adaptive & Perfective (الصيانة التكيفية والتحسينية)

| الملف | المسار | الوصف |
|-------|--------|-------|
| M4 Adaptive & Perfective | `docs/maintenance/M4-adaptive-perfective.md` | توثيق الصيانة التكيفية والتحسينية لـ M4 |

**أدلة الأدلة (Evidence) – M4:**
| الملف | المسار | الوصف |
|-------|--------|-------|
| M4 After All Tests | `docs/maintenance/evidence/M4-after-all-tests.txt` | نتائج الاختبارات بعد M4 |
| M4 After Docker Build | `docs/maintenance/evidence/M4-after-docker-build.txt` | نتيجة بناء Docker بعد M4 |
| M4 After Docker Tests | `docs/maintenance/evidence/M4-after-docker-tests.txt` | نتائج اختبار Docker بعد M4 |
| M4 Collectstatic | `docs/maintenance/evidence/M4-collectstatic.txt` | نتيجة collectstatic بعد M4 |

---

## M5 – Waiting List & Preventive (قائمة الانتظار والصيانة الوقائية)

| الملف | المسار | الوصف |
|-------|--------|-------|
| M5 Maintenance Log | `M5_MAINTENANCE_LOG.md` (في الجذر) | سجل صيانة M5 |
| M5 Module Diagram | `M5_MODULE_DIAGRAM.md` (في الجذر) | الرسم التخطيطي للوحدات ومخطط حالات الانتظار |

---

## M6 – Final QA & Handover (ضمان الجودة النهائي والتسليم)

| الملف | المسار | الوصف |
|-------|--------|-------|
| M6 Installation Guide | `M6_INSTALLATION_GUIDE.md` (في الجذر) | دليل التثبيت والإعداد |
| M6 User Guide | `M6_USER_GUIDE.md` (في الجذر) | دليل المستخدم |
| M6 Maintenance History | `M6_MAINTENANCE_HISTORY.md` (في الجذر) | سجل الصيانة الكامل (M1-M6) |
| M6 Defect Assessment | `M6_DEFECT_ASSESSMENT.md` (في الجذر) | تقييم العيوب النهائي |
| M6 Testing Documentation | `M6_TESTING_DOCUMENTATION.md` (في الجذر) | توثيق الاختبار |
| M6 Final Report | `M6_REPORT.md` (في الجذر) | التقرير النهائي (15 قسم) |
| M6 Presentation | `M6_PRESENTATION.md` (في الجذر) | شرائح العرض التقديمي (15 شريحة) |
| M6 Git Contribution | `M6_GIT_CONTRIBUTION_HISTORY.md` (في الجذر) | سجل المساهمات في Git |

---

## 🔗 روابط سريعة للوصول المباشر

| milestone | رابط الفرع على GitHub |
|-----------|----------------------|
| M1 – Baseline | https://github.com/raniamohamedesawy/restaurant-booking-maintenance/tree/m1-baseline |
| M2 – Assessment | https://github.com/raniamohamedesawy/restaurant-booking-maintenance/tree/m2-assessment |
| M3 – Corrective | https://github.com/raniamohamedesawy/restaurant-booking-maintenance/tree/m3-corrective |
| M4 – Adaptive & Perfective | https://github.com/raniamohamedesawy/restaurant-booking-maintenance/tree/m4-adaptive-perfective |
| M5 – Waiting List & Preventive | https://github.com/raniamohamedesawy/restaurant-booking-maintenance/tree/m5-waiting-list-preventive |
| M6 – Final QA & Handover | https://github.com/raniamohamedesawy/restaurant-booking-maintenance/tree/m6-final-qa |

---

## 📌 ملخص عدد ملفات التوثيق لكل milestone

| milestone | عدد ملفات التوثيق | الموقع |
|-----------|-------------------|--------|
| M1 | 1 ملف + 3 أدلة | `docs/maintenance/` |
| M2 | 6 ملفات + 1 دليل | `docs/maintenance/` |
| M3 | 2 ملفات + 9 تقارير عيوب + أدلة متعددة | `docs/maintenance/` + `docs/maintenance/M3-defects/` |
| M4 | 1 ملف + 4 أدلة | `docs/maintenance/` |
| M5 | 2 ملفات | الجذر `/` |
| M6 | 8 ملفات | الجذر `/` |

---

**ملاحظة:** جميع ملفات التوثيق أعلاه موجودة في المستودع على GitHub ويمكنك الوصول إليها من خلال الروابط في الجدول أعلاه أو من خلال تصفح الفروع الخاصة بكل milestone.
