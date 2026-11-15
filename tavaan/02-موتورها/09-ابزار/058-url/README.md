# نمای کلی ممیزی — URL (URL)

> **شناسه:** DOC-ENG-URL-00 · **جزء:** URL (URL) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

دستکاری URL.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.url` · گروه: `utility`

## وابستگی‌ها

موتور 52 — String (رشته)

## مانیفست

```json
{
  "id": "engine.url",
  "name": "URL",
  "persian_name": "URL",
  "number": 58,
  "layer": 1,
  "phase": 198,
  "group": "utility",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.string"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای URL را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-URL-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-URL-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-URL-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-URL-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-URL-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-URL-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-URL-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-URL-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-URL-08`
- [9. امنیت](09-security.md) — `DOC-ENG-URL-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-URL-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-URL-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-URL-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-URL-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-URL-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-URL-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-URL-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-URL-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-URL-AGENT`
