# Agent.md — هماهنگ‌کنندهٔ مانیفست (Manifest Coordinator)

> **شناسه:** DOC-ENG-MANIFEST-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ مانیفست (Manifest Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی هماهنگ‌کنندهٔ مانیفست است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ مانیفست (Manifest Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.manifest-coordinator`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-MANIFEST-COORDINATOR-`
- **قرارداد:** `EngineContract`
- **گروه:** orchestration · **لایه:** 3 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-MANIFEST-COORDINATOR-01`, `DOC-ENG-MANIFEST-COORDINATOR-02`, `DOC-ENG-MANIFEST-COORDINATOR-03`, `DOC-ENG-MANIFEST-COORDINATOR-04`, `DOC-ENG-MANIFEST-COORDINATOR-05`, `DOC-ENG-MANIFEST-COORDINATOR-06`, `DOC-ENG-MANIFEST-COORDINATOR-07`, `DOC-ENG-MANIFEST-COORDINATOR-08`, `DOC-ENG-MANIFEST-COORDINATOR-09`, `DOC-ENG-MANIFEST-COORDINATOR-10`, `DOC-ENG-MANIFEST-COORDINATOR-11`, `DOC-ENG-MANIFEST-COORDINATOR-12`, `DOC-ENG-MANIFEST-COORDINATOR-13`, `DOC-ENG-MANIFEST-COORDINATOR-14`, `DOC-ENG-MANIFEST-COORDINATOR-15`, `DOC-ENG-MANIFEST-COORDINATOR-16`, `DOC-ENG-MANIFEST-COORDINATOR-17`، و `DOC-ENG-MANIFEST-COORDINATOR-AGENT` (این فایل).

## وابستگی‌ها

موتور 6 — File (فایل)، موتور 4 — Config (پیکربندی)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.manifest-coordinator",
  "name": "Manifest Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ مانیفست",
  "number": 49,
  "layer": 3,
  "phase": 940,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file",
    "engine.config"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی هماهنگ‌کنندهٔ مانیفست، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-MANIFEST-COORDINATOR-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
