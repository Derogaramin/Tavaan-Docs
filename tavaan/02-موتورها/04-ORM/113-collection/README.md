# نمای کلی ممیزی — مجموعه (Collection)

> **شناسه:** DOC-ENG-COLLECTION-00 · **جزء:** مجموعه (Collection) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مجموعهٔ اشیای دامنهٔ قابل فیلتر/map/reduce.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.collection` · گروه: `orm`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.collection",
  "name": "Collection",
  "persian_name": "مجموعه",
  "number": 113,
  "layer": 0,
  "phase": 350,
  "group": "orm",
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای مجموعه را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-COLLECTION-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-COLLECTION-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-COLLECTION-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-COLLECTION-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-COLLECTION-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-COLLECTION-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-COLLECTION-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-COLLECTION-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-COLLECTION-08`
- [9. امنیت](09-security.md) — `DOC-ENG-COLLECTION-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-COLLECTION-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-COLLECTION-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-COLLECTION-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-COLLECTION-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-COLLECTION-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-COLLECTION-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-COLLECTION-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-COLLECTION-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-COLLECTION-AGENT`
