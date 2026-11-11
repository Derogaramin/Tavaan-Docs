# نمای کلی ممیزی — احراز هویت (Auth)

> **شناسه:** DOC-ENG-AUTH-00 · **جزء:** احراز هویت (Auth) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

احراز هویت چندروشی و انتقال هویت.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.auth` · گروه: `security`

## وابستگی‌ها

موتور 23 — Password (رمز عبور)، موتور 31 — Session (نشست)

## مانیفست

```json
{
  "id": "engine.auth",
  "name": "Auth",
  "persian_name": "احراز هویت",
  "number": 24,
  "layer": 2,
  "phase": 330,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.password",
    "engine.session"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای احراز هویت را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-AUTH-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-AUTH-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-AUTH-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-AUTH-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-AUTH-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-AUTH-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-AUTH-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-AUTH-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-AUTH-08`
- [9. امنیت](09-security.md) — `DOC-ENG-AUTH-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-AUTH-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-AUTH-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-AUTH-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-AUTH-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-AUTH-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-AUTH-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-AUTH-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-AUTH-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-AUTH-AGENT`
