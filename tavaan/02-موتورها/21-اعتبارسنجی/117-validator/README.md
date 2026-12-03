# نمای کلی ممیزی — اعتبارسنج (Validator)

> **شناسه:** DOC-ENG-VALIDATOR-00 · **جزء:** اعتبارسنج (Validator) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

اعتبارسنجی ورودی با Rule Object و RuleContract.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.validator` · گروه: `validation` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 118 — Error Bag (کیسهٔ خطا)

## مانیفست

```json
{
  "id": "engine.validator",
  "name": "Validator",
  "persian_name": "اعتبارسنج",
  "number": 117,
  "layer": 2,
  "phase": 390,
  "group": "validation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.error-bag"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-VALIDATOR-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-VALIDATOR-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-VALIDATOR-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-VALIDATOR-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-VALIDATOR-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-VALIDATOR-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-VALIDATOR-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-VALIDATOR-08`
- [9. امنیت](09-security.md) — `DOC-ENG-VALIDATOR-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-VALIDATOR-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-VALIDATOR-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-VALIDATOR-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-VALIDATOR-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-VALIDATOR-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-VALIDATOR-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-VALIDATOR-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-VALIDATOR-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-VALIDATOR-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
