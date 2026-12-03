# نمای کلی ممیزی — صفحه‌بندی (Pagination)

> **شناسه:** DOC-ENG-PAGINATION-00 · **جزء:** صفحه‌بندی (Pagination) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

صفحه‌بندی نتایج با page/perPage/total.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.pagination` · گروه: `orm` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 15 — Query Builder (سازندهٔ کوئری)

## مانیفست

```json
{
  "id": "engine.pagination",
  "name": "Pagination",
  "persian_name": "صفحه‌بندی",
  "number": 114,
  "layer": 2,
  "phase": 360,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.query-builder"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-PAGINATION-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-PAGINATION-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-PAGINATION-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-PAGINATION-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-PAGINATION-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-PAGINATION-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-PAGINATION-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-PAGINATION-08`
- [9. امنیت](09-security.md) — `DOC-ENG-PAGINATION-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-PAGINATION-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-PAGINATION-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-PAGINATION-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-PAGINATION-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-PAGINATION-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-PAGINATION-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-PAGINATION-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-PAGINATION-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-PAGINATION-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
