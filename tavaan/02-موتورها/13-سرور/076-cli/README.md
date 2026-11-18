# نمای کلی ممیزی — خط فرمان (CLI)

> **شناسه:** DOC-ENG-CLI-00 · **جزء:** خط فرمان (CLI) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

اپلیکیشن خط فرمان و ثبت‌نام دستورات.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.cli` · گروه: `server`

## وابستگی‌ها

موتور 5 — Container (کانتینر)

## مانیفست

```json
{
  "id": "engine.cli",
  "name": "CLI",
  "persian_name": "خط فرمان",
  "number": 76,
  "layer": 2,
  "phase": 750,
  "group": "server",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.container"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای خط فرمان را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-CLI-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-CLI-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-CLI-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-CLI-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-CLI-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-CLI-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-CLI-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-CLI-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-CLI-08`
- [9. امنیت](09-security.md) — `DOC-ENG-CLI-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-CLI-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-CLI-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-CLI-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-CLI-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-CLI-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-CLI-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-CLI-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-CLI-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-CLI-AGENT`
