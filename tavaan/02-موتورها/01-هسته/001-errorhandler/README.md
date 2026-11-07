# نمای کلی ممیزی — مدیریت خطا (ErrorHandler)

> **شناسه:** DOC-ENG-ERRORHANDLER-00 · **جزء:** مدیریت خطا (ErrorHandler) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

ثبت error handler پیش از هر چیز و تبدیل خطاهای PHP به استثنای Tavaan.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.errorhandler` · گروه: `kernel`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.errorhandler",
  "name": "ErrorHandler",
  "persian_name": "مدیریت خطا",
  "number": 1,
  "layer": 0,
  "phase": 0,
  "group": "kernel",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای مدیریت خطا را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-ERRORHANDLER-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-ERRORHANDLER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-ERRORHANDLER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-ERRORHANDLER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-ERRORHANDLER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-ERRORHANDLER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-ERRORHANDLER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-ERRORHANDLER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-ERRORHANDLER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-ERRORHANDLER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-ERRORHANDLER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-ERRORHANDLER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-ERRORHANDLER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-ERRORHANDLER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-ERRORHANDLER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-ERRORHANDLER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-ERRORHANDLER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-ERRORHANDLER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-ERRORHANDLER-AGENT`
