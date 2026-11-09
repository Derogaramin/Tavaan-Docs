# Agent.md — سازندهٔ کوئری (Query Builder)

> **شناسه:** DOC-ENG-QUERY-BUILDER-AGENT · **جزء:** سازندهٔ کوئری (Query Builder) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی سازندهٔ کوئری است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** سازندهٔ کوئری (Query Builder)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.query-builder`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-QUERY-BUILDER-`
- **قرارداد:** `EngineContract`
- **گروه:** persistence · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-QUERY-BUILDER-01`, `DOC-ENG-QUERY-BUILDER-02`, `DOC-ENG-QUERY-BUILDER-03`, `DOC-ENG-QUERY-BUILDER-04`, `DOC-ENG-QUERY-BUILDER-05`, `DOC-ENG-QUERY-BUILDER-06`, `DOC-ENG-QUERY-BUILDER-07`, `DOC-ENG-QUERY-BUILDER-08`, `DOC-ENG-QUERY-BUILDER-09`, `DOC-ENG-QUERY-BUILDER-10`, `DOC-ENG-QUERY-BUILDER-11`, `DOC-ENG-QUERY-BUILDER-12`, `DOC-ENG-QUERY-BUILDER-13`, `DOC-ENG-QUERY-BUILDER-14`, `DOC-ENG-QUERY-BUILDER-15`, `DOC-ENG-QUERY-BUILDER-16`, `DOC-ENG-QUERY-BUILDER-17`، و `DOC-ENG-QUERY-BUILDER-AGENT` (این فایل).

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.query-builder",
  "name": "Query Builder",
  "persian_name": "سازندهٔ کوئری",
  "number": 15,
  "layer": 2,
  "phase": 210,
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

هنگام پیاده‌سازی یا ممیزی سازندهٔ کوئری، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-QUERY-BUILDER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
