# نمای کلی ممیزی — سازندهٔ طرح‌واره (Schema Builder)

> **شناسه:** DOC-ENG-SCHEMA-BUILDER-00 · **جزء:** سازندهٔ طرح‌واره (Schema Builder) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

ساخت طرح‌واره به‌صورت برنامه‌نویسی.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.schema-builder` · گروه: `persistence`

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## مانیفست

```json
{
  "id": "engine.schema-builder",
  "name": "Schema Builder",
  "persian_name": "سازندهٔ طرح‌واره",
  "number": 122,
  "layer": 2,
  "phase": 205,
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای سازندهٔ طرح‌واره را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-SCHEMA-BUILDER-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-SCHEMA-BUILDER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-SCHEMA-BUILDER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-SCHEMA-BUILDER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-SCHEMA-BUILDER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-SCHEMA-BUILDER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-SCHEMA-BUILDER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-SCHEMA-BUILDER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-SCHEMA-BUILDER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-SCHEMA-BUILDER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-SCHEMA-BUILDER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-SCHEMA-BUILDER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-SCHEMA-BUILDER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-SCHEMA-BUILDER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-SCHEMA-BUILDER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-SCHEMA-BUILDER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-SCHEMA-BUILDER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-SCHEMA-BUILDER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-SCHEMA-BUILDER-AGENT`
