# نمای کلی ممیزی — هماهنگ‌کنندهٔ رویداد (Event Coordinator)

> **شناسه:** DOC-ENG-EVENT-COORDINATOR-00 · **جزء:** هماهنگ‌کنندهٔ رویداد (Event Coordinator) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

تجمیع رویدادها، اتصال شنونده‌ها، نسخه‌بندی طرح‌واره و Outbox.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.event-coordinator` · گروه: `orchestration`

## وابستگی‌ها

موتور 71 — Event Bus (اتوبوس رویداد)

## مانیفست

```json
{
  "id": "engine.event-coordinator",
  "name": "Event Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ رویداد",
  "number": 47,
  "layer": 3,
  "phase": 920,
  "group": "orchestration",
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

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای هماهنگ‌کنندهٔ رویداد را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-EVENT-COORDINATOR-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-EVENT-COORDINATOR-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-EVENT-COORDINATOR-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-EVENT-COORDINATOR-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-EVENT-COORDINATOR-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-EVENT-COORDINATOR-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-EVENT-COORDINATOR-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-EVENT-COORDINATOR-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-EVENT-COORDINATOR-08`
- [9. امنیت](09-security.md) — `DOC-ENG-EVENT-COORDINATOR-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-EVENT-COORDINATOR-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-EVENT-COORDINATOR-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-EVENT-COORDINATOR-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-EVENT-COORDINATOR-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-EVENT-COORDINATOR-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-EVENT-COORDINATOR-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-EVENT-COORDINATOR-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-EVENT-COORDINATOR-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-EVENT-COORDINATOR-AGENT`
