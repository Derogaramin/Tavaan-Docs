# نمای کلی ممیزی — اعتبارسنجی فارسی (Persian Validation)

> **شناسه:** DOC-ENG-PERSIAN-VALIDATION-00 · **جزء:** اعتبارسنجی فارسی (Persian Validation) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

اعتبارسنجی کد ملی، شبا، کارت بانکی، کد پستی، شناسه شرکت، تلفن.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.persian-validation` · گروه: `persian-first`

## وابستگی‌ها

موتور 117 — Validator (اعتبارسنج)

## مانیفست

```json
{
  "id": "engine.persian-validation",
  "name": "Persian Validation",
  "persian_name": "اعتبارسنجی فارسی",
  "number": 80,
  "layer": 1,
  "phase": 830,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.validator"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای اعتبارسنجی فارسی را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-PERSIAN-VALIDATION-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-PERSIAN-VALIDATION-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-PERSIAN-VALIDATION-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-PERSIAN-VALIDATION-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-PERSIAN-VALIDATION-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-PERSIAN-VALIDATION-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-PERSIAN-VALIDATION-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-PERSIAN-VALIDATION-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-PERSIAN-VALIDATION-08`
- [9. امنیت](09-security.md) — `DOC-ENG-PERSIAN-VALIDATION-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-PERSIAN-VALIDATION-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-PERSIAN-VALIDATION-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-PERSIAN-VALIDATION-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-PERSIAN-VALIDATION-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-PERSIAN-VALIDATION-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-PERSIAN-VALIDATION-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-PERSIAN-VALIDATION-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-PERSIAN-VALIDATION-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-PERSIAN-VALIDATION-AGENT`
