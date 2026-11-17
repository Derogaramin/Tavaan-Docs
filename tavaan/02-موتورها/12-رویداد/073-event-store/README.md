# نمای کلی ممیزی — ذخیرهٔ رویداد (Event Store)

> **شناسه:** DOC-ENG-EVENT-STORE-00 · **جزء:** ذخیرهٔ رویداد (Event Store) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

ذخیرهٔ رویداد برای تحلیل (Event Sourcing اختیاری).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.event-store` · گروه: `event`

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)، موتور 71 — Event Bus (اتوبوس رویداد)

## مانیفست

```json
{
  "id": "engine.event-store",
  "name": "Event Store",
  "persian_name": "ذخیرهٔ رویداد",
  "number": 73,
  "layer": 2,
  "phase": 720,
  "group": "event",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.database",
    "engine.event-bus"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای ذخیرهٔ رویداد را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-EVENT-STORE-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-EVENT-STORE-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-EVENT-STORE-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-EVENT-STORE-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-EVENT-STORE-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-EVENT-STORE-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-EVENT-STORE-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-EVENT-STORE-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-EVENT-STORE-08`
- [9. امنیت](09-security.md) — `DOC-ENG-EVENT-STORE-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-EVENT-STORE-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-EVENT-STORE-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-EVENT-STORE-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-EVENT-STORE-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-EVENT-STORE-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-EVENT-STORE-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-EVENT-STORE-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-EVENT-STORE-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-EVENT-STORE-AGENT`
