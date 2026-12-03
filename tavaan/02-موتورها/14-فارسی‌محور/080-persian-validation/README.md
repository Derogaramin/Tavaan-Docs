# نمای کلی ممیزی — اعتبارسنجی فارسی (Persian Validation)

> **شناسه:** DOC-ENG-PERSIAN-VALIDATION-00 · **جزء:** اعتبارسنجی فارسی (Persian Validation) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

اعتبارسنجی کد ملی، شبا، کارت بانکی، کد پستی، شناسه شرکت، تلفن.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.persian-validation` · گروه: `persian-first` · لایه: `1` · پروفایل: `shared و full` · بقا: `vital`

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

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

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

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
