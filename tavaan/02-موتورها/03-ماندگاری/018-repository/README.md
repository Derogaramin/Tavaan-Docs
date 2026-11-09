# نمای کلی ممیزی — مخزن (Repository)

> **شناسه:** DOC-ENG-REPOSITORY-00 · **جزء:** مخزن (Repository) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

الگوی Repository قراردادمحور برای دسترسی دامنه‌ای به داده.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.repository` · گروه: `persistence`

## وابستگی‌ها

موتور 15 — Query Builder (سازندهٔ کوئری)، موتور 105 — ORM Core (هستهٔ ORM)

## مانیفست

```json
{
  "id": "engine.repository",
  "name": "Repository",
  "persian_name": "مخزن",
  "number": 18,
  "layer": 2,
  "phase": 240,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.query-builder",
    "engine.orm-core"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای مخزن را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-REPOSITORY-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-REPOSITORY-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-REPOSITORY-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-REPOSITORY-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-REPOSITORY-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-REPOSITORY-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-REPOSITORY-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-REPOSITORY-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-REPOSITORY-08`
- [9. امنیت](09-security.md) — `DOC-ENG-REPOSITORY-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-REPOSITORY-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-REPOSITORY-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-REPOSITORY-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-REPOSITORY-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-REPOSITORY-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-REPOSITORY-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-REPOSITORY-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-REPOSITORY-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-REPOSITORY-AGENT`
