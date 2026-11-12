# نمای کلی ممیزی — اسرار (Secret)

> **شناسه:** DOC-ENG-SECRET-00 · **جزء:** اسرار (Secret) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مدیریت Secrets با SecretProvider (فایل خارج از document root/Vault).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.secret` · گروه: `security`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.secret",
  "name": "Secret",
  "persian_name": "اسرار",
  "number": 29,
  "layer": 1,
  "phase": 380,
  "group": "security",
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای اسرار را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-SECRET-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-SECRET-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-SECRET-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-SECRET-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-SECRET-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-SECRET-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-SECRET-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-SECRET-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-SECRET-08`
- [9. امنیت](09-security.md) — `DOC-ENG-SECRET-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-SECRET-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-SECRET-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-SECRET-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-SECRET-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-SECRET-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-SECRET-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-SECRET-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-SECRET-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-SECRET-AGENT`
