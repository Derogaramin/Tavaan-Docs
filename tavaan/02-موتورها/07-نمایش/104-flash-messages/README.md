# نمای کلی ممیزی — پیام‌های یک‌بارمصرف (Flash Messages)

> **شناسه:** DOC-ENG-FLASH-MESSAGES-00 · **جزء:** پیام‌های یک‌بارمصرف (Flash Messages) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

پیام‌های یک‌بارمصرف.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.flash-messages` · گروه: `presentation`

## وابستگی‌ها

موتور 31 — Session (نشست)، موتور 42 — View (نما)

## مانیفست

```json
{
  "id": "engine.flash-messages",
  "name": "Flash Messages",
  "persian_name": "پیام‌های یک‌بارمصرف",
  "number": 104,
  "layer": 2,
  "phase": 570,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.session",
    "engine.view"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای پیام‌های یک‌بارمصرف را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-FLASH-MESSAGES-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-FLASH-MESSAGES-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-FLASH-MESSAGES-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-FLASH-MESSAGES-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-FLASH-MESSAGES-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-FLASH-MESSAGES-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-FLASH-MESSAGES-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-FLASH-MESSAGES-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-FLASH-MESSAGES-08`
- [9. امنیت](09-security.md) — `DOC-ENG-FLASH-MESSAGES-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-FLASH-MESSAGES-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-FLASH-MESSAGES-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-FLASH-MESSAGES-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-FLASH-MESSAGES-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-FLASH-MESSAGES-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-FLASH-MESSAGES-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-FLASH-MESSAGES-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-FLASH-MESSAGES-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-FLASH-MESSAGES-AGENT`
