# نمای کلی ممیزی — تصویر (Image)

> **شناسه:** DOC-ENG-IMAGE-00 · **جزء:** تصویر (Image) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

پردازش تصویر: تغییر اندازه، برش، تبدیل فرمت، بندانگشتی.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.image` · گروه: `io`

## وابستگی‌ها

موتور 6 — File (فایل)

## مانیفست

```json
{
  "id": "engine.image",
  "name": "Image",
  "persian_name": "تصویر",
  "number": 11,
  "layer": 2,
  "phase": 100,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.file"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای تصویر را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-IMAGE-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-IMAGE-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-IMAGE-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-IMAGE-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-IMAGE-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-IMAGE-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-IMAGE-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-IMAGE-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-IMAGE-08`
- [9. امنیت](09-security.md) — `DOC-ENG-IMAGE-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-IMAGE-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-IMAGE-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-IMAGE-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-IMAGE-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-IMAGE-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-IMAGE-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-IMAGE-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-IMAGE-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-IMAGE-AGENT`
