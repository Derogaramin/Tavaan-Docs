# نمای کلی ممیزی — زمان‌سنج (Timestampable)

> **شناسه:** DOC-ENG-TIMESTAMPABLE-00 · **جزء:** زمان‌سنج (Timestampable) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مدیریت خودکار created_at/updated_at.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.timestampable` · گروه: `orm`

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## مانیفست

```json
{
  "id": "engine.timestampable",
  "name": "Timestampable",
  "persian_name": "زمان‌سنج",
  "number": 112,
  "layer": 2,
  "phase": 340,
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای زمان‌سنج را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-TIMESTAMPABLE-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-TIMESTAMPABLE-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-TIMESTAMPABLE-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-TIMESTAMPABLE-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-TIMESTAMPABLE-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-TIMESTAMPABLE-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-TIMESTAMPABLE-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-TIMESTAMPABLE-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-TIMESTAMPABLE-08`
- [9. امنیت](09-security.md) — `DOC-ENG-TIMESTAMPABLE-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-TIMESTAMPABLE-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-TIMESTAMPABLE-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-TIMESTAMPABLE-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-TIMESTAMPABLE-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-TIMESTAMPABLE-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-TIMESTAMPABLE-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-TIMESTAMPABLE-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-TIMESTAMPABLE-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-TIMESTAMPABLE-AGENT`
