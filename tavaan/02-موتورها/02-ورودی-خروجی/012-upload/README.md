# نمای کلی ممیزی — آپلود (Upload)

> **شناسه:** DOC-ENG-UPLOAD-00 · **جزء:** آپلود (Upload) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مدیریت فایل‌های آپلودی با اعتبارسنجی MIME/اندازه و ذخیرهٔ خارج از document root.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.upload` · گروه: `io`

## وابستگی‌ها

موتور 6 — File (فایل)، موتور 11 — Image (تصویر)

## مانیفست

```json
{
  "id": "engine.upload",
  "name": "Upload",
  "persian_name": "آپلود",
  "number": 12,
  "layer": 2,
  "phase": 110,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file",
    "engine.image"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای آپلود را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-UPLOAD-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-UPLOAD-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-UPLOAD-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-UPLOAD-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-UPLOAD-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-UPLOAD-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-UPLOAD-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-UPLOAD-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-UPLOAD-08`
- [9. امنیت](09-security.md) — `DOC-ENG-UPLOAD-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-UPLOAD-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-UPLOAD-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-UPLOAD-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-UPLOAD-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-UPLOAD-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-UPLOAD-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-UPLOAD-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-UPLOAD-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-UPLOAD-AGENT`
