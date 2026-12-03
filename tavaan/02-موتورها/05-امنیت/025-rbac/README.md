# نمای کلی ممیزی — کنترل دسترسی مبتنی بر نقش (RBAC)

> **شناسه:** DOC-ENG-RBAC-00 · **جزء:** کنترل دسترسی مبتنی بر نقش (RBAC) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

کنترل دسترسی مبتنی بر نقش و سطح.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.rbac` · گروه: `security` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 24 — Auth (احراز هویت)

## مانیفست

```json
{
  "id": "engine.rbac",
  "name": "RBAC",
  "persian_name": "کنترل دسترسی مبتنی بر نقش",
  "number": 25,
  "layer": 2,
  "phase": 340,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.auth"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-RBAC-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-RBAC-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-RBAC-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-RBAC-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-RBAC-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-RBAC-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-RBAC-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-RBAC-08`
- [9. امنیت](09-security.md) — `DOC-ENG-RBAC-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-RBAC-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-RBAC-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-RBAC-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-RBAC-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-RBAC-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-RBAC-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-RBAC-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-RBAC-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-RBAC-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
