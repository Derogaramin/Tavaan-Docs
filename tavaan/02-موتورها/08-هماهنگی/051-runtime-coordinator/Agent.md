# Agent.md — هماهنگ‌کنندهٔ Runtime (Runtime Coordinator)

> **شناسه:** DOC-ENG-RUNTIME-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ Runtime (Runtime Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی هماهنگ‌کنندهٔ Runtime است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ Runtime (Runtime Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.runtime-coordinator`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-RUNTIME-COORDINATOR-`
- **قرارداد:** `EngineContract`
- **گروه:** orchestration · **لایه:** 3 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-RUNTIME-COORDINATOR-01`, `DOC-ENG-RUNTIME-COORDINATOR-02`, `DOC-ENG-RUNTIME-COORDINATOR-03`, `DOC-ENG-RUNTIME-COORDINATOR-04`, `DOC-ENG-RUNTIME-COORDINATOR-05`, `DOC-ENG-RUNTIME-COORDINATOR-06`, `DOC-ENG-RUNTIME-COORDINATOR-07`, `DOC-ENG-RUNTIME-COORDINATOR-08`, `DOC-ENG-RUNTIME-COORDINATOR-09`, `DOC-ENG-RUNTIME-COORDINATOR-10`, `DOC-ENG-RUNTIME-COORDINATOR-11`, `DOC-ENG-RUNTIME-COORDINATOR-12`, `DOC-ENG-RUNTIME-COORDINATOR-13`, `DOC-ENG-RUNTIME-COORDINATOR-14`, `DOC-ENG-RUNTIME-COORDINATOR-15`, `DOC-ENG-RUNTIME-COORDINATOR-16`, `DOC-ENG-RUNTIME-COORDINATOR-17`، و `DOC-ENG-RUNTIME-COORDINATOR-AGENT` (این فایل).

## وابستگی‌ها

موتور 5 — Container (کانتینر)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.runtime-coordinator",
  "name": "Runtime Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ Runtime",
  "number": 51,
  "layer": 3,
  "phase": 960,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.container"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی هماهنگ‌کنندهٔ Runtime، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-RUNTIME-COORDINATOR-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
