# نمای کلی ممیزی — واحد کار (Unit of Work)

> **شناسه:** DOC-ENG-UNIT-OF-WORK-00 · **جزء:** واحد کار (Unit of Work) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مدیریت تراکنش و تغییرات Entity با ترتیب صحیح INSERT/UPDATE/DELETE.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.unit-of-work` · گروه: `orm` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 17 — Transaction (تراکنش)، موتور 107 — Identity Map (نگاشت هویت)

## مانیفست

```json
{
  "id": "engine.unit-of-work",
  "name": "Unit of Work",
  "persian_name": "واحد کار",
  "number": 108,
  "layer": 2,
  "phase": 300,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.transaction",
    "engine.identity-map"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-UNIT-OF-WORK-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-UNIT-OF-WORK-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-UNIT-OF-WORK-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-UNIT-OF-WORK-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-UNIT-OF-WORK-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-UNIT-OF-WORK-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-UNIT-OF-WORK-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-UNIT-OF-WORK-08`
- [9. امنیت](09-security.md) — `DOC-ENG-UNIT-OF-WORK-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-UNIT-OF-WORK-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-UNIT-OF-WORK-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-UNIT-OF-WORK-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-UNIT-OF-WORK-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-UNIT-OF-WORK-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-UNIT-OF-WORK-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-UNIT-OF-WORK-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-UNIT-OF-WORK-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-UNIT-OF-WORK-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
