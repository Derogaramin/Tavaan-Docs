# نمای کلی ممیزی — سازندهٔ کوئری (Query Builder)

> **شناسه:** DOC-ENG-QUERY-BUILDER-00 · **جزء:** سازندهٔ کوئری (Query Builder) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

ساخت کوئری SQL با پارامترسازی خودکار و prepared statements.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.query-builder` · گروه: `persistence`

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## مانیفست

```json
{
  "id": "engine.query-builder",
  "name": "Query Builder",
  "persian_name": "سازندهٔ کوئری",
  "number": 15,
  "layer": 2,
  "phase": 210,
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای سازندهٔ کوئری را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-QUERY-BUILDER-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-QUERY-BUILDER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-QUERY-BUILDER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-QUERY-BUILDER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-QUERY-BUILDER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-QUERY-BUILDER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-QUERY-BUILDER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-QUERY-BUILDER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-QUERY-BUILDER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-QUERY-BUILDER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-QUERY-BUILDER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-QUERY-BUILDER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-QUERY-BUILDER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-QUERY-BUILDER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-QUERY-BUILDER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-QUERY-BUILDER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-QUERY-BUILDER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-QUERY-BUILDER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-QUERY-BUILDER-AGENT`
