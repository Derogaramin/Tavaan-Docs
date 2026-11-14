# Agent.md — هماهنگ‌کنندهٔ معماری (Architecture Coordinator)

> **شناسه:** DOC-ENG-ARCHITECTURE-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ معماری (Architecture Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی هماهنگ‌کنندهٔ معماری است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ معماری (Architecture Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.architecture-coordinator`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-ARCHITECTURE-COORDINATOR-`
- **قرارداد:** `EngineContract`
- **گروه:** orchestration · **لایه:** 3 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-ARCHITECTURE-COORDINATOR-01`, `DOC-ENG-ARCHITECTURE-COORDINATOR-02`, `DOC-ENG-ARCHITECTURE-COORDINATOR-03`, `DOC-ENG-ARCHITECTURE-COORDINATOR-04`, `DOC-ENG-ARCHITECTURE-COORDINATOR-05`, `DOC-ENG-ARCHITECTURE-COORDINATOR-06`, `DOC-ENG-ARCHITECTURE-COORDINATOR-07`, `DOC-ENG-ARCHITECTURE-COORDINATOR-08`, `DOC-ENG-ARCHITECTURE-COORDINATOR-09`, `DOC-ENG-ARCHITECTURE-COORDINATOR-10`, `DOC-ENG-ARCHITECTURE-COORDINATOR-11`, `DOC-ENG-ARCHITECTURE-COORDINATOR-12`, `DOC-ENG-ARCHITECTURE-COORDINATOR-13`, `DOC-ENG-ARCHITECTURE-COORDINATOR-14`, `DOC-ENG-ARCHITECTURE-COORDINATOR-15`, `DOC-ENG-ARCHITECTURE-COORDINATOR-16`, `DOC-ENG-ARCHITECTURE-COORDINATOR-17`، و `DOC-ENG-ARCHITECTURE-COORDINATOR-AGENT` (این فایل).

## وابستگی‌ها

موتور 5 — Container (کانتینر)، موتور 49 — Manifest Coordinator (هماهنگ‌کنندهٔ مانیفست)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.architecture-coordinator",
  "name": "Architecture Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ معماری",
  "number": 45,
  "layer": 3,
  "phase": 900,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.container",
    "engine.manifest-coordinator"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی هماهنگ‌کنندهٔ معماری، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-ARCHITECTURE-COORDINATOR-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
