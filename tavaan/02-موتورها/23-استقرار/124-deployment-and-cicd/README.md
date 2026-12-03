# نمای کلی ممیزی — استقرار و CI/CD (Deployment & CI/CD)

> **شناسه:** DOC-ENG-DEPLOYMENT-AND-CICD-00 · **جزء:** استقرار و CI/CD (Deployment & CI/CD) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

خودکارسازی استقرار، اجرای تست، تحلیل ایستا، بررسی سبک کد و مدیریت محیط‌های staging/production. فقط دستور deploy را اضافه می‌کند؛ test:run و quality:analyze از CLI به ارث برده می‌شوند.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.deployment-and-cicd` · گروه: `devops` · لایه: `2` · پروفایل: `shared و full` · بقا: `non-vital`

## وابستگی‌ها

موتور 76 — CLI (خط فرمان)، موتور 85 — Test Runner (اجراکنندهٔ تست)، موتور 89 — Static Analyzer (تحلیل‌گر ایستا)، موتور 90 — Code Style (سبک کد)

## مانیفست

```json
{
  "id": "engine.deployment-and-cicd",
  "name": "Deployment & CI/CD",
  "persian_name": "استقرار و CI/CD",
  "number": 124,
  "layer": 2,
  "phase": 1160,
  "group": "devops",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.cli",
    "engine.test-runner",
    "engine.static-analyzer",
    "engine.code-style"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-08`
- [9. امنیت](09-security.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-DEPLOYMENT-AND-CICD-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
