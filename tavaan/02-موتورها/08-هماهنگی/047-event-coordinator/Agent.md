# Agent.md — هماهنگ‌کنندهٔ رویداد (Event Coordinator)

> **شناسه:** DOC-ENG-EVENT-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ رویداد (Event Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی هماهنگ‌کنندهٔ رویداد است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ رویداد (Event Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.event-coordinator`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-EVENT-COORDINATOR-`
- **قرارداد:** `EngineContract`
- **گروه:** orchestration · **لایه:** 3 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-EVENT-COORDINATOR-01`, `DOC-ENG-EVENT-COORDINATOR-02`, `DOC-ENG-EVENT-COORDINATOR-03`, `DOC-ENG-EVENT-COORDINATOR-04`, `DOC-ENG-EVENT-COORDINATOR-05`, `DOC-ENG-EVENT-COORDINATOR-06`, `DOC-ENG-EVENT-COORDINATOR-07`, `DOC-ENG-EVENT-COORDINATOR-08`, `DOC-ENG-EVENT-COORDINATOR-09`, `DOC-ENG-EVENT-COORDINATOR-10`, `DOC-ENG-EVENT-COORDINATOR-11`, `DOC-ENG-EVENT-COORDINATOR-12`, `DOC-ENG-EVENT-COORDINATOR-13`, `DOC-ENG-EVENT-COORDINATOR-14`, `DOC-ENG-EVENT-COORDINATOR-15`, `DOC-ENG-EVENT-COORDINATOR-16`, `DOC-ENG-EVENT-COORDINATOR-17`، و `DOC-ENG-EVENT-COORDINATOR-AGENT` (این فایل).

## وابستگی‌ها

موتور 71 — Event Bus (اتوبوس رویداد)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.event-coordinator",
  "name": "Event Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ رویداد",
  "number": 47,
  "layer": 3,
  "phase": 920,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.event-bus"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی هماهنگ‌کنندهٔ رویداد، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-EVENT-COORDINATOR-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
