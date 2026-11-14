# Agent.md — هماهنگ‌کنندهٔ نقش و سطح (Role & Level Coordinator)

> **شناسه:** DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ نقش و سطح (Role & Level Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی هماهنگ‌کنندهٔ نقش و سطح است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ نقش و سطح (Role & Level Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.role-and-level-coordinator`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-`
- **قرارداد:** `EngineContract`
- **گروه:** orchestration · **لایه:** 3 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-01`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-02`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-03`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-04`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-05`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-06`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-07`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-08`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-09`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-10`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-11`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-12`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-13`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-14`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-15`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-16`, `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-17`، و `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-AGENT` (این فایل).

## وابستگی‌ها

موتور 25 — RBAC (کنترل دسترسی مبتنی بر نقش)، موتور 24 — Auth (احراز هویت)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.role-and-level-coordinator",
  "name": "Role & Level Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ نقش و سطح",
  "number": 46,
  "layer": 3,
  "phase": 910,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.rbac",
    "engine.auth"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی هماهنگ‌کنندهٔ نقش و سطح، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
