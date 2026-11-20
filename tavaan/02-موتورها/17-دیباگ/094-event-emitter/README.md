# نمای کلی ممیزی — صدورکنندهٔ رویداد (Event Emitter)

> **شناسه:** DOC-ENG-EVENT-EMITTER-00 · **جزء:** صدورکنندهٔ رویداد (Event Emitter) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

صدور رویدادهای توسعه (غیرفعال در تولید).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.event-emitter` · گروه: `debug`

## وابستگی‌ها

موتور 71 — Event Bus (اتوبوس رویداد)

## مانیفست

```json
{
  "id": "engine.event-emitter",
  "name": "Event Emitter",
  "persian_name": "صدورکنندهٔ رویداد",
  "number": 94,
  "layer": 2,
  "phase": 1090,
  "group": "debug",
  "profile": [
    "dev"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.event-bus"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای صدورکنندهٔ رویداد را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-EVENT-EMITTER-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-EVENT-EMITTER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-EVENT-EMITTER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-EVENT-EMITTER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-EVENT-EMITTER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-EVENT-EMITTER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-EVENT-EMITTER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-EVENT-EMITTER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-EVENT-EMITTER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-EVENT-EMITTER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-EVENT-EMITTER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-EVENT-EMITTER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-EVENT-EMITTER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-EVENT-EMITTER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-EVENT-EMITTER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-EVENT-EMITTER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-EVENT-EMITTER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-EVENT-EMITTER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-EVENT-EMITTER-AGENT`
