# نمای کلی ممیزی — یکپارچه‌سازی و Webhook (Integration & Webhook)

> **شناسه:** DOC-ENG-INTEGRATION-AND-WEBHOOK-00 · **جزء:** یکپارچه‌سازی و Webhook (Integration & Webhook) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مدیریت ارتباط با APIهای خارجی، ثبت و مدیریت Webhook، اعتبارسنجی امضا، تلاش مجدد و پردازش ناهمگام رویدادهای خارجی.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.integration-and-webhook` · گروه: `integration`

## وابستگی‌ها

موتور 8 — Http Client (کلاینت HTTP)، موتور 29 — Secret (اسرار)، موتور 67 — Queue (صف)، موتور 70 — Outbox (صندوق خروجی)

## مانیفست

```json
{
  "id": "engine.integration-and-webhook",
  "name": "Integration & Webhook",
  "persian_name": "یکپارچه‌سازی و Webhook",
  "number": 123,
  "layer": 2,
  "phase": 690,
  "group": "integration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.http-client",
    "engine.secret",
    "engine.queue",
    "engine.outbox"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای یکپارچه‌سازی و Webhook را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-INTEGRATION-AND-WEBHOOK-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-08`
- [9. امنیت](09-security.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-INTEGRATION-AND-WEBHOOK-AGENT`
