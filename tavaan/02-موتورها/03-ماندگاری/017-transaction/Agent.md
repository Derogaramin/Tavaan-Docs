# Agent.md — تراکنش (Transaction)

> **شناسه:** DOC-ENG-TRANSACTION-AGENT · **جزء:** تراکنش (Transaction) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی تراکنش است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** تراکنش (Transaction)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.transaction`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-TRANSACTION-`
- **قرارداد:** `EngineContract`
- **گروه:** persistence · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-TRANSACTION-01`, `DOC-ENG-TRANSACTION-02`, `DOC-ENG-TRANSACTION-03`, `DOC-ENG-TRANSACTION-04`, `DOC-ENG-TRANSACTION-05`, `DOC-ENG-TRANSACTION-06`, `DOC-ENG-TRANSACTION-07`, `DOC-ENG-TRANSACTION-08`, `DOC-ENG-TRANSACTION-09`, `DOC-ENG-TRANSACTION-10`, `DOC-ENG-TRANSACTION-11`, `DOC-ENG-TRANSACTION-12`, `DOC-ENG-TRANSACTION-13`, `DOC-ENG-TRANSACTION-14`, `DOC-ENG-TRANSACTION-15`, `DOC-ENG-TRANSACTION-16`, `DOC-ENG-TRANSACTION-17`، و `DOC-ENG-TRANSACTION-AGENT` (این فایل).

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.transaction",
  "name": "Transaction",
  "persian_name": "تراکنش",
  "number": 17,
  "layer": 2,
  "phase": 230,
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

هنگام پیاده‌سازی یا ممیزی تراکنش، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-TRANSACTION-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
