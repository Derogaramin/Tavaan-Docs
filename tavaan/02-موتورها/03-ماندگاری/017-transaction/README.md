# نمای کلی ممیزی — تراکنش (Transaction)

> **شناسه:** DOC-ENG-TRANSACTION-00 · **جزء:** تراکنش (Transaction) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مدیریت تراکنش‌های پایگاه داده.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.transaction` · گروه: `persistence`

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## مانیفست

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

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای تراکنش را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-TRANSACTION-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-TRANSACTION-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-TRANSACTION-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-TRANSACTION-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-TRANSACTION-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-TRANSACTION-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-TRANSACTION-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-TRANSACTION-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-TRANSACTION-08`
- [9. امنیت](09-security.md) — `DOC-ENG-TRANSACTION-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-TRANSACTION-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-TRANSACTION-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-TRANSACTION-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-TRANSACTION-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-TRANSACTION-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-TRANSACTION-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-TRANSACTION-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-TRANSACTION-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-TRANSACTION-AGENT`
