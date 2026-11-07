# نمای کلی ممیزی — بارگذار خودکار (Autoloader)

> **شناسه:** DOC-ENG-AUTOLOADER-00 · **جزء:** بارگذار خودکار (Autoloader) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

بارگذاری کلاس‌ها با PSR-4 و classmap؛ در تولید نگاشت‌محور و در توسعه fallback.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.autoloader` · گروه: `kernel`

## وابستگی‌ها

موتور 1 — ErrorHandler (مدیریت خطا)

## مانیفست

```json
{
  "id": "engine.autoloader",
  "name": "Autoloader",
  "persian_name": "بارگذار خودکار",
  "number": 2,
  "layer": 0,
  "phase": 10,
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای بارگذار خودکار را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-AUTOLOADER-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-AUTOLOADER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-AUTOLOADER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-AUTOLOADER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-AUTOLOADER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-AUTOLOADER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-AUTOLOADER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-AUTOLOADER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-AUTOLOADER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-AUTOLOADER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-AUTOLOADER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-AUTOLOADER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-AUTOLOADER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-AUTOLOADER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-AUTOLOADER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-AUTOLOADER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-AUTOLOADER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-AUTOLOADER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-AUTOLOADER-AGENT`
