# Agent.md — استخر اتصال (Connection Pool)

> **شناسه:** DOC-ENG-CONNECTION-POOL-AGENT · **جزء:** استخر اتصال (Connection Pool) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی استخر اتصال است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** استخر اتصال (Connection Pool)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.connection-pool`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-CONNECTION-POOL-`
- **قرارداد:** `EngineContract`
- **گروه:** persistence · **لایه:** 2 · **پروفایل:** ['full']

## شناسه‌های جنبه‌ای

`DOC-ENG-CONNECTION-POOL-01`, `DOC-ENG-CONNECTION-POOL-02`, `DOC-ENG-CONNECTION-POOL-03`, `DOC-ENG-CONNECTION-POOL-04`, `DOC-ENG-CONNECTION-POOL-05`, `DOC-ENG-CONNECTION-POOL-06`, `DOC-ENG-CONNECTION-POOL-07`, `DOC-ENG-CONNECTION-POOL-08`, `DOC-ENG-CONNECTION-POOL-09`, `DOC-ENG-CONNECTION-POOL-10`, `DOC-ENG-CONNECTION-POOL-11`, `DOC-ENG-CONNECTION-POOL-12`, `DOC-ENG-CONNECTION-POOL-13`, `DOC-ENG-CONNECTION-POOL-14`, `DOC-ENG-CONNECTION-POOL-15`, `DOC-ENG-CONNECTION-POOL-16`, `DOC-ENG-CONNECTION-POOL-17`، و `DOC-ENG-CONNECTION-POOL-AGENT` (این فایل).

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.connection-pool",
  "name": "Connection Pool",
  "persian_name": "استخر اتصال",
  "number": 19,
  "layer": 2,
  "phase": 250,
  "group": "persistence",
  "profile": [
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.database"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی استخر اتصال، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-CONNECTION-POOL-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
