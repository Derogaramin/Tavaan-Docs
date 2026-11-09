# Agent.md — مهاجرت (Migration)

> **شناسه:** DOC-ENG-MIGRATION-AGENT · **جزء:** مهاجرت (Migration) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی مهاجرت است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** مهاجرت (Migration)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.migration`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-MIGRATION-`
- **قرارداد:** `EngineContract`
- **گروه:** persistence · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-MIGRATION-01`, `DOC-ENG-MIGRATION-02`, `DOC-ENG-MIGRATION-03`, `DOC-ENG-MIGRATION-04`, `DOC-ENG-MIGRATION-05`, `DOC-ENG-MIGRATION-06`, `DOC-ENG-MIGRATION-07`, `DOC-ENG-MIGRATION-08`, `DOC-ENG-MIGRATION-09`, `DOC-ENG-MIGRATION-10`, `DOC-ENG-MIGRATION-11`, `DOC-ENG-MIGRATION-12`, `DOC-ENG-MIGRATION-13`, `DOC-ENG-MIGRATION-14`, `DOC-ENG-MIGRATION-15`, `DOC-ENG-MIGRATION-16`, `DOC-ENG-MIGRATION-17`، و `DOC-ENG-MIGRATION-AGENT` (این فایل).

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)، موتور 15 — Query Builder (سازندهٔ کوئری)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.migration",
  "name": "Migration",
  "persian_name": "مهاجرت",
  "number": 16,
  "layer": 2,
  "phase": 220,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.database",
    "engine.query-builder"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی مهاجرت، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-MIGRATION-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
