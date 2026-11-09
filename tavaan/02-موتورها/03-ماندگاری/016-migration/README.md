# نمای کلی ممیزی — مهاجرت (Migration)

> **شناسه:** DOC-ENG-MIGRATION-00 · **جزء:** مهاجرت (Migration) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مهاجرت طرح‌وارهٔ قابل rollback و additive.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.migration` · گروه: `persistence`

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)، موتور 15 — Query Builder (سازندهٔ کوئری)

## مانیفست

```json
{
  "id": "engine.migration",
  "name": "Migration",
  "persian_name": "مهاجرت",
  "number": 16,
  "layer": 2,
  "phase": 220,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.database",
    "engine.query-builder"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای مهاجرت را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-MIGRATION-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-MIGRATION-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-MIGRATION-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-MIGRATION-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-MIGRATION-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-MIGRATION-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-MIGRATION-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-MIGRATION-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-MIGRATION-08`
- [9. امنیت](09-security.md) — `DOC-ENG-MIGRATION-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-MIGRATION-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-MIGRATION-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-MIGRATION-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-MIGRATION-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-MIGRATION-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-MIGRATION-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-MIGRATION-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-MIGRATION-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-MIGRATION-AGENT`
