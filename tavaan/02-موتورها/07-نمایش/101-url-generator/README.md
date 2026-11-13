# نمای کلی ممیزی — تولیدکنندهٔ URL (URL Generator)

> **شناسه:** DOC-ENG-URL-GENERATOR-00 · **جزء:** تولیدکنندهٔ URL (URL Generator) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

تولید URL از مسیر نام‌دار.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.url-generator` · گروه: `presentation`

## وابستگی‌ها

موتور 41 — Router (مسیریاب)

## مانیفست

```json
{
  "id": "engine.url-generator",
  "name": "URL Generator",
  "persian_name": "تولیدکنندهٔ URL",
  "number": 101,
  "layer": 2,
  "phase": 535,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.router"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای تولیدکنندهٔ URL را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-URL-GENERATOR-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-URL-GENERATOR-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-URL-GENERATOR-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-URL-GENERATOR-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-URL-GENERATOR-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-URL-GENERATOR-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-URL-GENERATOR-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-URL-GENERATOR-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-URL-GENERATOR-08`
- [9. امنیت](09-security.md) — `DOC-ENG-URL-GENERATOR-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-URL-GENERATOR-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-URL-GENERATOR-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-URL-GENERATOR-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-URL-GENERATOR-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-URL-GENERATOR-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-URL-GENERATOR-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-URL-GENERATOR-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-URL-GENERATOR-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-URL-GENERATOR-AGENT`
