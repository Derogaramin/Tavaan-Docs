# نمای کلی ممیزی — حذف نرم (Soft Delete)

> **شناسه:** DOC-ENG-SOFT-DELETE-00 · **جزء:** حذف نرم (Soft Delete) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

حذف نرم با deleted_at.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.soft-delete` · گروه: `orm`

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## مانیفست

```json
{
  "id": "engine.soft-delete",
  "name": "Soft Delete",
  "persian_name": "حذف نرم",
  "number": 111,
  "layer": 2,
  "phase": 330,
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای حذف نرم را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-SOFT-DELETE-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-SOFT-DELETE-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-SOFT-DELETE-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-SOFT-DELETE-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-SOFT-DELETE-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-SOFT-DELETE-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-SOFT-DELETE-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-SOFT-DELETE-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-SOFT-DELETE-08`
- [9. امنیت](09-security.md) — `DOC-ENG-SOFT-DELETE-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-SOFT-DELETE-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-SOFT-DELETE-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-SOFT-DELETE-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-SOFT-DELETE-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-SOFT-DELETE-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-SOFT-DELETE-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-SOFT-DELETE-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-SOFT-DELETE-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-SOFT-DELETE-AGENT`
