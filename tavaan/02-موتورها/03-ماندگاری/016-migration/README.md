# نمای کلی ممیزی — مهاجرت (Migration)

> **شناسه:** DOC-ENG-MIGRATION-00 · **جزء:** مهاجرت (Migration) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مهاجرت طرح‌وارهٔ قابل rollback و additive.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.migration` · گروه: `persistence` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)، موتور 15 — Query Builder (سازندهٔ کوئری)

## مانیفست

```json
{
  "id": "engine.migration",
  "name": "Migration",
  "persian_name": "مهاجرت",
  "number": 16,
  "layer": 2,
  "phase": 220,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.database",
    "engine.query-builder"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-MIGRATION-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-MIGRATION-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-MIGRATION-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-MIGRATION-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-MIGRATION-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-MIGRATION-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-MIGRATION-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-MIGRATION-08`
- [9. امنیت](09-security.md) — `DOC-ENG-MIGRATION-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-MIGRATION-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-MIGRATION-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-MIGRATION-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-MIGRATION-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-MIGRATION-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-MIGRATION-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-MIGRATION-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-MIGRATION-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-MIGRATION-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
