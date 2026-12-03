# نمای کلی ممیزی — هیدراتور (Hydrator)

> **شناسه:** DOC-ENG-HYDRATOR-00 · **جزء:** هیدراتور (Hydrator) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

تبدیل ردیف به Entity و برعکس با type casting و Value Object.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.hydrator` · گروه: `orm` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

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

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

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

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
