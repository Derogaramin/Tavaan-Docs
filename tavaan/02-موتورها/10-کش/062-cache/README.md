# نمای کلی ممیزی — کش (Cache)

> **شناسه:** DOC-ENG-CACHE-00 · **جزء:** کش (Cache) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

انتزاع کش با تگ، TTL و invalidation گروهی.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.cache` · گروه: `cache`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.cache",
  "name": "Cache",
  "persian_name": "کش",
  "number": 62,
  "layer": 1,
  "phase": 600,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": true
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای کش را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-CACHE-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-CACHE-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-CACHE-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-CACHE-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-CACHE-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-CACHE-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-CACHE-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-CACHE-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-CACHE-08`
- [9. امنیت](09-security.md) — `DOC-ENG-CACHE-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-CACHE-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-CACHE-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-CACHE-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-CACHE-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-CACHE-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-CACHE-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-CACHE-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-CACHE-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-CACHE-AGENT`
