# نمای کلی ممیزی — آرشیو (Archive)

> **شناسه:** DOC-ENG-ARCHIVE-00 · **جزء:** آرشیو (Archive) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مدیریت zip و tar.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.archive` · گروه: `io`

## وابستگی‌ها

موتور 6 — File (فایل)

## مانیفست

```json
{
  "id": "engine.archive",
  "name": "Archive",
  "persian_name": "آرشیو",
  "number": 10,
  "layer": 2,
  "phase": 90,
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای آرشیو را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-ARCHIVE-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-ARCHIVE-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-ARCHIVE-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-ARCHIVE-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-ARCHIVE-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-ARCHIVE-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-ARCHIVE-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-ARCHIVE-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-ARCHIVE-08`
- [9. امنیت](09-security.md) — `DOC-ENG-ARCHIVE-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-ARCHIVE-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-ARCHIVE-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-ARCHIVE-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-ARCHIVE-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-ARCHIVE-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-ARCHIVE-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-ARCHIVE-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-ARCHIVE-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-ARCHIVE-AGENT`
