# نمای کلی ممیزی — هماهنگ‌کنندهٔ منابع (Resource Coordinator)

> **شناسه:** DOC-ENG-RESOURCE-COORDINATOR-00 · **جزء:** هماهنگ‌کنندهٔ منابع (Resource Coordinator) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

تجمیع اعلان منابع، تطبیق با محیط و تأمین/رد صریح.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.resource-coordinator` · گروه: `orchestration` · لایه: `3` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## مانیفست

```json
{
  "id": "engine.resource-coordinator",
  "name": "Resource Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ منابع",
  "number": 50,
  "layer": 3,
  "phase": 950,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.config"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-RESOURCE-COORDINATOR-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-RESOURCE-COORDINATOR-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-RESOURCE-COORDINATOR-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-RESOURCE-COORDINATOR-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-RESOURCE-COORDINATOR-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-RESOURCE-COORDINATOR-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-RESOURCE-COORDINATOR-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-RESOURCE-COORDINATOR-08`
- [9. امنیت](09-security.md) — `DOC-ENG-RESOURCE-COORDINATOR-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-RESOURCE-COORDINATOR-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-RESOURCE-COORDINATOR-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-RESOURCE-COORDINATOR-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-RESOURCE-COORDINATOR-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-RESOURCE-COORDINATOR-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-RESOURCE-COORDINATOR-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-RESOURCE-COORDINATOR-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-RESOURCE-COORDINATOR-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-RESOURCE-COORDINATOR-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
