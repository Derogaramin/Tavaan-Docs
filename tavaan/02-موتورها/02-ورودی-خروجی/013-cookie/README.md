# نمای کلی ممیزی — کوکی (Cookie)

> **شناسه:** DOC-ENG-COOKIE-00 · **جزء:** کوکی (Cookie) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مدیریت کوکی با HttpOnly/Secure/SameSite.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.cookie` · گروه: `io`

## وابستگی‌ها

موتور 38 — Request (درخواست)، موتور 39 — Response (پاسخ)

## مانیفست

```json
{
  "id": "engine.cookie",
  "name": "Cookie",
  "persian_name": "کوکی",
  "number": 13,
  "layer": 2,
  "phase": 120,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.request",
    "engine.response"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای کوکی را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-COOKIE-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-COOKIE-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-COOKIE-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-COOKIE-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-COOKIE-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-COOKIE-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-COOKIE-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-COOKIE-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-COOKIE-08`
- [9. امنیت](09-security.md) — `DOC-ENG-COOKIE-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-COOKIE-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-COOKIE-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-COOKIE-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-COOKIE-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-COOKIE-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-COOKIE-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-COOKIE-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-COOKIE-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-COOKIE-AGENT`
