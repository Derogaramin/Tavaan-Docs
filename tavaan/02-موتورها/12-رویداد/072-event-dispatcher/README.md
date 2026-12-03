# نمای کلی ممیزی — توزیع‌کنندهٔ رویداد (Event Dispatcher)

> **شناسه:** DOC-ENG-EVENT-DISPATCHER-00 · **جزء:** توزیع‌کنندهٔ رویداد (Event Dispatcher) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

توزیع رویداد به شنونده‌ها.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.event-dispatcher` · گروه: `event` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 71 — Event Bus (اتوبوس رویداد)

## مانیفست

```json
{
  "id": "engine.event-dispatcher",
  "name": "Event Dispatcher",
  "persian_name": "توزیع‌کنندهٔ رویداد",
  "number": 72,
  "layer": 2,
  "phase": 710,
  "group": "event",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.event-bus"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-EVENT-DISPATCHER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-EVENT-DISPATCHER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-EVENT-DISPATCHER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-EVENT-DISPATCHER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-EVENT-DISPATCHER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-EVENT-DISPATCHER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-EVENT-DISPATCHER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-EVENT-DISPATCHER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-EVENT-DISPATCHER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-EVENT-DISPATCHER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-EVENT-DISPATCHER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-EVENT-DISPATCHER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-EVENT-DISPATCHER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-EVENT-DISPATCHER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-EVENT-DISPATCHER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-EVENT-DISPATCHER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-EVENT-DISPATCHER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-EVENT-DISPATCHER-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
