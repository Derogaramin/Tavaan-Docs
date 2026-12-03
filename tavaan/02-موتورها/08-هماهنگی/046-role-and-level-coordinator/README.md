# نمای کلی ممیزی — هماهنگ‌کنندهٔ نقش و سطح (Role & Level Coordinator)

> **شناسه:** DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-00 · **جزء:** هماهنگ‌کنندهٔ نقش و سطح (Role & Level Coordinator) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

تجمیع و اعمال مجوزها، نقش‌ها و سطوح (RBAC/Auth/Policy/Audit).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.role-and-level-coordinator` · گروه: `orchestration` · لایه: `3` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 25 — RBAC (کنترل دسترسی مبتنی بر نقش)، موتور 24 — Auth (احراز هویت)

## مانیفست

```json
{
  "id": "engine.role-and-level-coordinator",
  "name": "Role & Level Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ نقش و سطح",
  "number": 46,
  "layer": 3,
  "phase": 910,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.rbac",
    "engine.auth"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-08`
- [9. امنیت](09-security.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
