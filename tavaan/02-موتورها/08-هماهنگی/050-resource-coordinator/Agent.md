# Agent.md — هماهنگ‌کنندهٔ منابع (Resource Coordinator)

> **شناسه:** DOC-ENG-RESOURCE-COORDINATOR-AGENT · **جزء:** هماهنگ‌کنندهٔ منابع (Resource Coordinator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی هماهنگ‌کنندهٔ منابع است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** هماهنگ‌کنندهٔ منابع (Resource Coordinator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.resource-coordinator`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-RESOURCE-COORDINATOR-`
- **قرارداد:** `EngineContract`
- **گروه:** orchestration · **لایه:** 3 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-RESOURCE-COORDINATOR-01`, `DOC-ENG-RESOURCE-COORDINATOR-02`, `DOC-ENG-RESOURCE-COORDINATOR-03`, `DOC-ENG-RESOURCE-COORDINATOR-04`, `DOC-ENG-RESOURCE-COORDINATOR-05`, `DOC-ENG-RESOURCE-COORDINATOR-06`, `DOC-ENG-RESOURCE-COORDINATOR-07`, `DOC-ENG-RESOURCE-COORDINATOR-08`, `DOC-ENG-RESOURCE-COORDINATOR-09`, `DOC-ENG-RESOURCE-COORDINATOR-10`, `DOC-ENG-RESOURCE-COORDINATOR-11`, `DOC-ENG-RESOURCE-COORDINATOR-12`, `DOC-ENG-RESOURCE-COORDINATOR-13`, `DOC-ENG-RESOURCE-COORDINATOR-14`, `DOC-ENG-RESOURCE-COORDINATOR-15`, `DOC-ENG-RESOURCE-COORDINATOR-16`, `DOC-ENG-RESOURCE-COORDINATOR-17`، و `DOC-ENG-RESOURCE-COORDINATOR-AGENT` (این فایل).

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.resource-coordinator",
  "name": "Resource Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ منابع",
  "number": 50,
  "layer": 3,
  "phase": 950,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.config"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی هماهنگ‌کنندهٔ منابع، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-RESOURCE-COORDINATOR-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
