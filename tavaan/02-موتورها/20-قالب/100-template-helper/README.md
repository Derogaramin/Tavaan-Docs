# نمای کلی ممیزی — کمکی قالب (Template Helper)

> **شناسه:** DOC-ENG-TEMPLATE-HELPER-00 · **جزء:** کمکی قالب (Template Helper) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

توابع کمکی قالب و HTML escaper.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.template-helper` · گروه: `template` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 42 — View (نما)

## مانیفست

```json
{
  "id": "engine.template-helper",
  "name": "Template Helper",
  "persian_name": "کمکی قالب",
  "number": 100,
  "layer": 2,
  "phase": 1150,
  "group": "template",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.view"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-TEMPLATE-HELPER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-TEMPLATE-HELPER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-TEMPLATE-HELPER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-TEMPLATE-HELPER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-TEMPLATE-HELPER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-TEMPLATE-HELPER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-TEMPLATE-HELPER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-TEMPLATE-HELPER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-TEMPLATE-HELPER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-TEMPLATE-HELPER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-TEMPLATE-HELPER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-TEMPLATE-HELPER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-TEMPLATE-HELPER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-TEMPLATE-HELPER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-TEMPLATE-HELPER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-TEMPLATE-HELPER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-TEMPLATE-HELPER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-TEMPLATE-HELPER-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
