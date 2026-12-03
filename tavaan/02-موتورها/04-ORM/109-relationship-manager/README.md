# نمای کلی ممیزی — مدیر رابطه (Relationship Manager)

> **شناسه:** DOC-ENG-RELATIONSHIP-MANAGER-00 · **جزء:** مدیر رابطه (Relationship Manager) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مدیریت رابطه‌ها (OneToOne/OneToMany/ManyToOne/ManyToMany).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.relationship-manager` · گروه: `orm` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## مانیفست

```json
{
  "id": "engine.relationship-manager",
  "name": "Relationship Manager",
  "persian_name": "مدیر رابطه",
  "number": 109,
  "layer": 2,
  "phase": 310,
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

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-RELATIONSHIP-MANAGER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-RELATIONSHIP-MANAGER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-RELATIONSHIP-MANAGER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-RELATIONSHIP-MANAGER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-RELATIONSHIP-MANAGER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-RELATIONSHIP-MANAGER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-RELATIONSHIP-MANAGER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-RELATIONSHIP-MANAGER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-RELATIONSHIP-MANAGER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-RELATIONSHIP-MANAGER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-RELATIONSHIP-MANAGER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-RELATIONSHIP-MANAGER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-RELATIONSHIP-MANAGER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-RELATIONSHIP-MANAGER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-RELATIONSHIP-MANAGER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-RELATIONSHIP-MANAGER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-RELATIONSHIP-MANAGER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-RELATIONSHIP-MANAGER-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
