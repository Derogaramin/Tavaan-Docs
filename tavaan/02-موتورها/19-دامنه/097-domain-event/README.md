# نمای کلی ممیزی — رویداد دامنه (Domain Event)

> **شناسه:** DOC-ENG-DOMAIN-EVENT-00 · **جزء:** رویداد دامنه (Domain Event) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

رویدادهای دامنه (DDD).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.domain-event` · گروه: `domain`

## وابستگی‌ها

موتور 71 — Event Bus (اتوبوس رویداد)

## مانیفست

```json
{
  "id": "engine.domain-event",
  "name": "Domain Event",
  "persian_name": "رویداد دامنه",
  "number": 97,
  "layer": 2,
  "phase": 1120,
  "group": "domain",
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای رویداد دامنه را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-DOMAIN-EVENT-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-DOMAIN-EVENT-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-DOMAIN-EVENT-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-DOMAIN-EVENT-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-DOMAIN-EVENT-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-DOMAIN-EVENT-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-DOMAIN-EVENT-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-DOMAIN-EVENT-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-DOMAIN-EVENT-08`
- [9. امنیت](09-security.md) — `DOC-ENG-DOMAIN-EVENT-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-DOMAIN-EVENT-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-DOMAIN-EVENT-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-DOMAIN-EVENT-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-DOMAIN-EVENT-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-DOMAIN-EVENT-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-DOMAIN-EVENT-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-DOMAIN-EVENT-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-DOMAIN-EVENT-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-DOMAIN-EVENT-AGENT`
