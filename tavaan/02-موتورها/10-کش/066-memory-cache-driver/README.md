# نمای کلی ممیزی — درایور کش حافظه (Memory Cache Driver)

> **شناسه:** DOC-ENG-MEMORY-CACHE-DRIVER-00 · **جزء:** درایور کش حافظه (Memory Cache Driver) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

درایور کش درون‌فرایندی.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.memory-cache-driver` · گروه: `cache`

## وابستگی‌ها

موتور 62 — Cache (کش)

## مانیفست

```json
{
  "id": "engine.memory-cache-driver",
  "name": "Memory Cache Driver",
  "persian_name": "درایور کش حافظه",
  "number": 66,
  "layer": 1,
  "phase": 640,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.cache"
  ],
  "swappable": true
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای درایور کش حافظه را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-MEMORY-CACHE-DRIVER-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-MEMORY-CACHE-DRIVER-AGENT`
