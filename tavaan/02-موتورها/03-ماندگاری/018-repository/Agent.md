# Agent.md — مخزن (Repository)

> **شناسه:** DOC-ENG-REPOSITORY-AGENT · **جزء:** مخزن (Repository) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی مخزن است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** مخزن (Repository)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.repository`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-REPOSITORY-`
- **قرارداد:** `EngineContract`
- **گروه:** persistence · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-REPOSITORY-01`, `DOC-ENG-REPOSITORY-02`, `DOC-ENG-REPOSITORY-03`, `DOC-ENG-REPOSITORY-04`, `DOC-ENG-REPOSITORY-05`, `DOC-ENG-REPOSITORY-06`, `DOC-ENG-REPOSITORY-07`, `DOC-ENG-REPOSITORY-08`, `DOC-ENG-REPOSITORY-09`, `DOC-ENG-REPOSITORY-10`, `DOC-ENG-REPOSITORY-11`, `DOC-ENG-REPOSITORY-12`, `DOC-ENG-REPOSITORY-13`, `DOC-ENG-REPOSITORY-14`, `DOC-ENG-REPOSITORY-15`, `DOC-ENG-REPOSITORY-16`, `DOC-ENG-REPOSITORY-17`، و `DOC-ENG-REPOSITORY-AGENT` (این فایل).

## وابستگی‌ها

موتور 15 — Query Builder (سازندهٔ کوئری)، موتور 105 — ORM Core (هستهٔ ORM)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.repository",
  "name": "Repository",
  "persian_name": "مخزن",
  "number": 18,
  "layer": 2,
  "phase": 240,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.query-builder",
    "engine.orm-core"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی مخزن، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-REPOSITORY-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
