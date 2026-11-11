# نمای کلی ممیزی — کپچا (Captcha)

> **شناسه:** DOC-ENG-CAPTCHA-00 · **جزء:** کپچا (Captcha) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

کپچای تصویری و صوتی بومی.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.captcha` · گروه: `security`

## وابستگی‌ها

موتور 38 — Request (درخواست)

## مانیفست

```json
{
  "id": "engine.captcha",
  "name": "Captcha",
  "persian_name": "کپچا",
  "number": 28,
  "layer": 2,
  "phase": 370,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.request"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای کپچا را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-CAPTCHA-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-CAPTCHA-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-CAPTCHA-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-CAPTCHA-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-CAPTCHA-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-CAPTCHA-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-CAPTCHA-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-CAPTCHA-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-CAPTCHA-08`
- [9. امنیت](09-security.md) — `DOC-ENG-CAPTCHA-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-CAPTCHA-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-CAPTCHA-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-CAPTCHA-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-CAPTCHA-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-CAPTCHA-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-CAPTCHA-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-CAPTCHA-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-CAPTCHA-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-CAPTCHA-AGENT`
