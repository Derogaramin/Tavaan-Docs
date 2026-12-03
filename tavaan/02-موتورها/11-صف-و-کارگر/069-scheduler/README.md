# نمای کلی ممیزی — زمان‌بند (Scheduler)

> **شناسه:** DOC-ENG-SCHEDULER-00 · **جزء:** زمان‌بند (Scheduler) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

زمان‌بندی وظایف (Cron در shared، daemon در full).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.scheduler` · گروه: `queue` · لایه: `2` · پروفایل: `shared و full` · بقا: `non-vital`

## وابستگی‌ها

موتور 67 — Queue (صف)

## مانیفست

```json
{
  "id": "engine.scheduler",
  "name": "Scheduler",
  "persian_name": "زمان‌بند",
  "number": 69,
  "layer": 2,
  "phase": 670,
  "group": "queue",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.queue"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-SCHEDULER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-SCHEDULER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-SCHEDULER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-SCHEDULER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-SCHEDULER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-SCHEDULER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-SCHEDULER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-SCHEDULER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-SCHEDULER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-SCHEDULER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-SCHEDULER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-SCHEDULER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-SCHEDULER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-SCHEDULER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-SCHEDULER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-SCHEDULER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-SCHEDULER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-SCHEDULER-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
