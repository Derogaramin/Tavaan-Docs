# نمای کلی ممیزی — مجموعه (Collection)

> **شناسه:** DOC-ENG-COLLECTION-00 · **جزء:** مجموعه (Collection) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مجموعهٔ اشیای دامنهٔ قابل فیلتر/map/reduce.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.collection` · گروه: `orm` · لایه: `0` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.collection",
  "name": "Collection",
  "persian_name": "مجموعه",
  "number": 113,
  "layer": 0,
  "phase": 350,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-COLLECTION-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-COLLECTION-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-COLLECTION-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-COLLECTION-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-COLLECTION-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-COLLECTION-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-COLLECTION-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-COLLECTION-08`
- [9. امنیت](09-security.md) — `DOC-ENG-COLLECTION-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-COLLECTION-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-COLLECTION-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-COLLECTION-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-COLLECTION-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-COLLECTION-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-COLLECTION-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-COLLECTION-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-COLLECTION-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-COLLECTION-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
