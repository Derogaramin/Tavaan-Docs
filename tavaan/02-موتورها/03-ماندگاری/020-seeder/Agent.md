# Agent.md — دادهٔ اولیه (Seeder)

> **شناسه:** DOC-ENG-SEEDER-AGENT · **جزء:** دادهٔ اولیه (Seeder) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی دادهٔ اولیه است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** دادهٔ اولیه (Seeder)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.seeder`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-SEEDER-`
- **قرارداد:** `EngineContract`
- **گروه:** persistence · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-SEEDER-01`, `DOC-ENG-SEEDER-02`, `DOC-ENG-SEEDER-03`, `DOC-ENG-SEEDER-04`, `DOC-ENG-SEEDER-05`, `DOC-ENG-SEEDER-06`, `DOC-ENG-SEEDER-07`, `DOC-ENG-SEEDER-08`, `DOC-ENG-SEEDER-09`, `DOC-ENG-SEEDER-10`, `DOC-ENG-SEEDER-11`, `DOC-ENG-SEEDER-12`, `DOC-ENG-SEEDER-13`, `DOC-ENG-SEEDER-14`, `DOC-ENG-SEEDER-15`, `DOC-ENG-SEEDER-16`, `DOC-ENG-SEEDER-17`، و `DOC-ENG-SEEDER-AGENT` (این فایل).

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.seeder",
  "name": "Seeder",
  "persian_name": "دادهٔ اولیه",
  "number": 20,
  "layer": 2,
  "phase": 260,
  "group": "persistence",
  "profile": [
    "shared",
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

هنگام پیاده‌سازی یا ممیزی دادهٔ اولیه، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-SEEDER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
