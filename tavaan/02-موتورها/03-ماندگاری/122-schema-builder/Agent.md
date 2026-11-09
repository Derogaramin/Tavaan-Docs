# Agent.md — سازندهٔ طرح‌واره (Schema Builder)

> **شناسه:** DOC-ENG-SCHEMA-BUILDER-AGENT · **جزء:** سازندهٔ طرح‌واره (Schema Builder) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی سازندهٔ طرح‌واره است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** سازندهٔ طرح‌واره (Schema Builder)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.schema-builder`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-SCHEMA-BUILDER-`
- **قرارداد:** `EngineContract`
- **گروه:** persistence · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-SCHEMA-BUILDER-01`, `DOC-ENG-SCHEMA-BUILDER-02`, `DOC-ENG-SCHEMA-BUILDER-03`, `DOC-ENG-SCHEMA-BUILDER-04`, `DOC-ENG-SCHEMA-BUILDER-05`, `DOC-ENG-SCHEMA-BUILDER-06`, `DOC-ENG-SCHEMA-BUILDER-07`, `DOC-ENG-SCHEMA-BUILDER-08`, `DOC-ENG-SCHEMA-BUILDER-09`, `DOC-ENG-SCHEMA-BUILDER-10`, `DOC-ENG-SCHEMA-BUILDER-11`, `DOC-ENG-SCHEMA-BUILDER-12`, `DOC-ENG-SCHEMA-BUILDER-13`, `DOC-ENG-SCHEMA-BUILDER-14`, `DOC-ENG-SCHEMA-BUILDER-15`, `DOC-ENG-SCHEMA-BUILDER-16`, `DOC-ENG-SCHEMA-BUILDER-17`، و `DOC-ENG-SCHEMA-BUILDER-AGENT` (این فایل).

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.schema-builder",
  "name": "Schema Builder",
  "persian_name": "سازندهٔ طرح‌واره",
  "number": 122,
  "layer": 2,
  "phase": 205,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.database"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی سازندهٔ طرح‌واره، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-SCHEMA-BUILDER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
