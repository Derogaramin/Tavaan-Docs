# نمای کلی ممیزی — سازندهٔ طرح‌واره (Schema Builder)

> **شناسه:** DOC-ENG-SCHEMA-BUILDER-00 · **جزء:** سازندهٔ طرح‌واره (Schema Builder) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

ساخت طرح‌واره به‌صورت برنامه‌نویسی.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.schema-builder` · گروه: `persistence` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## مانیفست

```json
{
  "id": "engine.schema-builder",
  "name": "Schema Builder",
  "persian_name": "سازندهٔ طرح‌واره",
  "number": 122,
  "layer": 2,
  "phase": 205,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.database"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-SCHEMA-BUILDER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-SCHEMA-BUILDER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-SCHEMA-BUILDER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-SCHEMA-BUILDER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-SCHEMA-BUILDER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-SCHEMA-BUILDER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-SCHEMA-BUILDER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-SCHEMA-BUILDER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-SCHEMA-BUILDER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-SCHEMA-BUILDER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-SCHEMA-BUILDER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-SCHEMA-BUILDER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-SCHEMA-BUILDER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-SCHEMA-BUILDER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-SCHEMA-BUILDER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-SCHEMA-BUILDER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-SCHEMA-BUILDER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-SCHEMA-BUILDER-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
