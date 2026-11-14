# Agent.md — هماهنگ‌کنندهٔ سرویس (Service Coordinator)

> **شناسه:** DOC-ENG-SERVICE-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ سرویس (Service Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی هماهنگ‌کنندهٔ سرویس است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ سرویس (Service Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.service-coordinator`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-SERVICE-COORDINATOR-`
- **قرارداد:** `EngineContract`
- **گروه:** orchestration · **لایه:** 3 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-SERVICE-COORDINATOR-01`, `DOC-ENG-SERVICE-COORDINATOR-02`, `DOC-ENG-SERVICE-COORDINATOR-03`, `DOC-ENG-SERVICE-COORDINATOR-04`, `DOC-ENG-SERVICE-COORDINATOR-05`, `DOC-ENG-SERVICE-COORDINATOR-06`, `DOC-ENG-SERVICE-COORDINATOR-07`, `DOC-ENG-SERVICE-COORDINATOR-08`, `DOC-ENG-SERVICE-COORDINATOR-09`, `DOC-ENG-SERVICE-COORDINATOR-10`, `DOC-ENG-SERVICE-COORDINATOR-11`, `DOC-ENG-SERVICE-COORDINATOR-12`, `DOC-ENG-SERVICE-COORDINATOR-13`, `DOC-ENG-SERVICE-COORDINATOR-14`, `DOC-ENG-SERVICE-COORDINATOR-15`, `DOC-ENG-SERVICE-COORDINATOR-16`, `DOC-ENG-SERVICE-COORDINATOR-17`، و `DOC-ENG-SERVICE-COORDINATOR-AGENT` (این فایل).

## وابستگی‌ها

موتور 5 — Container (کانتینر)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.service-coordinator",
  "name": "Service Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ سرویس",
  "number": 48,
  "layer": 3,
  "phase": 930,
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

هنگام پیاده‌سازی یا ممیزی هماهنگ‌کنندهٔ سرویس، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-SERVICE-COORDINATOR-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
