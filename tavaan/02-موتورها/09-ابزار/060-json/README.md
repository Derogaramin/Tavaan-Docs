# نمای کلی ممیزی — JSON (JSON)

> **شناسه:** DOC-ENG-JSON-00 · **جزء:** JSON (JSON) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

رمزگذاری و رمزگشایی JSON.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.json` · گروه: `utility`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.json",
  "name": "JSON",
  "persian_name": "JSON",
  "number": 60,
  "layer": 0,
  "phase": 201,
  "group": "utility",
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای JSON را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-JSON-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-JSON-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-JSON-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-JSON-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-JSON-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-JSON-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-JSON-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-JSON-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-JSON-08`
- [9. امنیت](09-security.md) — `DOC-ENG-JSON-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-JSON-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-JSON-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-JSON-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-JSON-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-JSON-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-JSON-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-JSON-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-JSON-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-JSON-AGENT`
