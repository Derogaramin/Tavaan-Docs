# نمای کلی ممیزی — محیط (Environment)

> **شناسه:** DOC-ENG-ENVIRONMENT-00 · **جزء:** محیط (Environment) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

خواندن و فراهم‌کردن متغیرهای محیطی.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.environment` · گروه: `kernel`

## وابستگی‌ها

موتور 1 — ErrorHandler (مدیریت خطا)

## مانیفست

```json
{
  "id": "engine.environment",
  "name": "Environment",
  "persian_name": "محیط",
  "number": 3,
  "layer": 0,
  "phase": 20,
  "group": "kernel",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.errorhandler"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای محیط را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-ENVIRONMENT-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-ENVIRONMENT-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-ENVIRONMENT-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-ENVIRONMENT-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-ENVIRONMENT-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-ENVIRONMENT-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-ENVIRONMENT-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-ENVIRONMENT-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-ENVIRONMENT-08`
- [9. امنیت](09-security.md) — `DOC-ENG-ENVIRONMENT-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-ENVIRONMENT-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-ENVIRONMENT-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-ENVIRONMENT-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-ENVIRONMENT-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-ENVIRONMENT-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-ENVIRONMENT-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-ENVIRONMENT-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-ENVIRONMENT-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-ENVIRONMENT-AGENT`
