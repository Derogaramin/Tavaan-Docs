# نمای کلی ممیزی — کامپایلر قالب (Template Compiler)

> **شناسه:** DOC-ENG-TEMPLATE-COMPILER-00 · **جزء:** کامپایلر قالب (Template Compiler) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

کامپایل قالب، ارث‌بری، partials و کش کامپایل‌شده.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.template-compiler` · گروه: `template` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 6 — File (فایل)

## مانیفست

```json
{
  "id": "engine.template-compiler",
  "name": "Template Compiler",
  "persian_name": "کامپایلر قالب",
  "number": 99,
  "layer": 2,
  "phase": 1140,
  "group": "template",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-TEMPLATE-COMPILER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-TEMPLATE-COMPILER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-TEMPLATE-COMPILER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-TEMPLATE-COMPILER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-TEMPLATE-COMPILER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-TEMPLATE-COMPILER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-TEMPLATE-COMPILER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-TEMPLATE-COMPILER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-TEMPLATE-COMPILER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-TEMPLATE-COMPILER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-TEMPLATE-COMPILER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-TEMPLATE-COMPILER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-TEMPLATE-COMPILER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-TEMPLATE-COMPILER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-TEMPLATE-COMPILER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-TEMPLATE-COMPILER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-TEMPLATE-COMPILER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-TEMPLATE-COMPILER-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
