# نمای کلی ممیزی — سازندهٔ فرم (Form Builder)

> **شناسه:** DOC-ENG-FORM-BUILDER-00 · **جزء:** سازندهٔ فرم (Form Builder) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

ساخت و رندر فرم و انواع فیلد.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.form-builder` · گروه: `presentation` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 42 — View (نما)، موتور 117 — Validator (اعتبارسنج)

## مانیفست

```json
{
  "id": "engine.form-builder",
  "name": "Form Builder",
  "persian_name": "سازندهٔ فرم",
  "number": 103,
  "layer": 2,
  "phase": 565,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.view",
    "engine.validator"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-FORM-BUILDER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-FORM-BUILDER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-FORM-BUILDER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-FORM-BUILDER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-FORM-BUILDER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-FORM-BUILDER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-FORM-BUILDER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-FORM-BUILDER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-FORM-BUILDER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-FORM-BUILDER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-FORM-BUILDER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-FORM-BUILDER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-FORM-BUILDER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-FORM-BUILDER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-FORM-BUILDER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-FORM-BUILDER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-FORM-BUILDER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-FORM-BUILDER-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
