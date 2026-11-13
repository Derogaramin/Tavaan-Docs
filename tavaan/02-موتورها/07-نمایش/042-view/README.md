# نمای کلی ممیزی — نما (View)

> **شناسه:** DOC-ENG-VIEW-00 · **جزء:** نما (View) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

رندر قالب با auto-escaping.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.view` · گروه: `presentation`

## وابستگی‌ها

موتور 99 — Template Compiler (کامپایلر قالب)

## مانیفست

```json
{
  "id": "engine.view",
  "name": "View",
  "persian_name": "نما",
  "number": 42,
  "layer": 2,
  "phase": 540,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.template-compiler"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای نما را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-VIEW-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-VIEW-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-VIEW-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-VIEW-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-VIEW-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-VIEW-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-VIEW-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-VIEW-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-VIEW-08`
- [9. امنیت](09-security.md) — `DOC-ENG-VIEW-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-VIEW-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-VIEW-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-VIEW-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-VIEW-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-VIEW-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-VIEW-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-VIEW-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-VIEW-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-VIEW-AGENT`
