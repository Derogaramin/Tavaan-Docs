# نمای کلی ممیزی — هستهٔ ORM (ORM Core)

> **شناسه:** DOC-ENG-ORM-CORE-00 · **جزء:** هستهٔ ORM (ORM Core) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

هماهنگی ORM و نگاشت فراداده با Attribute.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.orm-core` · گروه: `orm`

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)، موتور 15 — Query Builder (سازندهٔ کوئری)

## مانیفست

```json
{
  "id": "engine.orm-core",
  "name": "ORM Core",
  "persian_name": "هستهٔ ORM",
  "number": 105,
  "layer": 2,
  "phase": 270,
  "group": "orm",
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای هستهٔ ORM را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-ORM-CORE-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-ORM-CORE-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-ORM-CORE-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-ORM-CORE-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-ORM-CORE-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-ORM-CORE-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-ORM-CORE-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-ORM-CORE-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-ORM-CORE-08`
- [9. امنیت](09-security.md) — `DOC-ENG-ORM-CORE-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-ORM-CORE-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-ORM-CORE-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-ORM-CORE-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-ORM-CORE-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-ORM-CORE-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-ORM-CORE-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-ORM-CORE-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-ORM-CORE-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-ORM-CORE-AGENT`
