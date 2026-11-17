# نمای کلی ممیزی — اتوبوس رویداد (Event Bus)

> **شناسه:** DOC-ENG-EVENT-BUS-00 · **جزء:** اتوبوس رویداد (Event Bus) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

اتوبوس انتشار رویداد.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.event-bus` · گروه: `event`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.event-bus",
  "name": "Event Bus",
  "persian_name": "اتوبوس رویداد",
  "number": 71,
  "layer": 2,
  "phase": 700,
  "group": "event",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای اتوبوس رویداد را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-EVENT-BUS-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-EVENT-BUS-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-EVENT-BUS-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-EVENT-BUS-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-EVENT-BUS-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-EVENT-BUS-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-EVENT-BUS-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-EVENT-BUS-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-EVENT-BUS-08`
- [9. امنیت](09-security.md) — `DOC-ENG-EVENT-BUS-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-EVENT-BUS-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-EVENT-BUS-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-EVENT-BUS-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-EVENT-BUS-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-EVENT-BUS-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-EVENT-BUS-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-EVENT-BUS-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-EVENT-BUS-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-EVENT-BUS-AGENT`
