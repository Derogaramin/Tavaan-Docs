# نمای کلی ممیزی — رمز عبور (Password)

> **شناسه:** DOC-ENG-PASSWORD-00 · **جزء:** رمز عبور (Password) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

هش و اعتبارسنجی رمز عبور.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.password` · گروه: `security`

## وابستگی‌ها

موتور 22 — Hashing (هش)

## مانیفست

```json
{
  "id": "engine.password",
  "name": "Password",
  "persian_name": "رمز عبور",
  "number": 23,
  "layer": 2,
  "phase": 320,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.hashing"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای رمز عبور را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-PASSWORD-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-PASSWORD-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-PASSWORD-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-PASSWORD-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-PASSWORD-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-PASSWORD-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-PASSWORD-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-PASSWORD-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-PASSWORD-08`
- [9. امنیت](09-security.md) — `DOC-ENG-PASSWORD-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-PASSWORD-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-PASSWORD-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-PASSWORD-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-PASSWORD-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-PASSWORD-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-PASSWORD-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-PASSWORD-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-PASSWORD-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-PASSWORD-AGENT`
