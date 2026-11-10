# نمای کلی ممیزی — هیدراتور (Hydrator)

> **شناسه:** DOC-ENG-HYDRATOR-00 · **جزء:** هیدراتور (Hydrator) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

تبدیل ردیف به Entity و برعکس با type casting و Value Object.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.hydrator` · گروه: `orm`

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## مانیفست

```json
{
  "id": "engine.hydrator",
  "name": "Hydrator",
  "persian_name": "هیدراتور",
  "number": 106,
  "layer": 2,
  "phase": 280,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.orm-core"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای هیدراتور را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-HYDRATOR-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-HYDRATOR-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-HYDRATOR-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-HYDRATOR-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-HYDRATOR-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-HYDRATOR-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-HYDRATOR-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-HYDRATOR-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-HYDRATOR-08`
- [9. امنیت](09-security.md) — `DOC-ENG-HYDRATOR-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-HYDRATOR-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-HYDRATOR-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-HYDRATOR-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-HYDRATOR-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-HYDRATOR-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-HYDRATOR-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-HYDRATOR-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-HYDRATOR-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-HYDRATOR-AGENT`
