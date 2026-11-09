# نمای کلی ممیزی — پایگاه داده (Database)

> **شناسه:** DOC-ENG-DATABASE-00 · **جزء:** پایگاه داده (Database) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

انتزاع پایگاه داده با درایورهای MySQL/SQLite/PostgreSQL.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.database` · گروه: `persistence`

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## مانیفست

```json
{
  "id": "engine.database",
  "name": "Database",
  "persian_name": "پایگاه داده",
  "number": 14,
  "layer": 2,
  "phase": 200,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.config"
  ],
  "swappable": true
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای پایگاه داده را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-DATABASE-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-DATABASE-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-DATABASE-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-DATABASE-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-DATABASE-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-DATABASE-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-DATABASE-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-DATABASE-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-DATABASE-08`
- [9. امنیت](09-security.md) — `DOC-ENG-DATABASE-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-DATABASE-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-DATABASE-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-DATABASE-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-DATABASE-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-DATABASE-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-DATABASE-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-DATABASE-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-DATABASE-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-DATABASE-AGENT`
