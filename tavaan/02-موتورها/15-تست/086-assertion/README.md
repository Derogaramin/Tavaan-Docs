# نمای کلی ممیزی — ادعا (Assertion)

> **شناسه:** DOC-ENG-ASSERTION-00 · **جزء:** ادعا (Assertion) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

ادعاهای تست (assertTrue/assertThrows/…).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.assertion` · گروه: `testing`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.assertion",
  "name": "Assertion",
  "persian_name": "ادعا",
  "number": 86,
  "layer": 0,
  "phase": 1010,
  "group": "testing",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای ادعا را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-ASSERTION-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-ASSERTION-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-ASSERTION-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-ASSERTION-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-ASSERTION-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-ASSERTION-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-ASSERTION-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-ASSERTION-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-ASSERTION-08`
- [9. امنیت](09-security.md) — `DOC-ENG-ASSERTION-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-ASSERTION-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-ASSERTION-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-ASSERTION-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-ASSERTION-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-ASSERTION-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-ASSERTION-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-ASSERTION-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-ASSERTION-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-ASSERTION-AGENT`
