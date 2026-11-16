# نمای کلی ممیزی — ULID (ULID)

> **شناسه:** DOC-ENG-ULID-00 · **جزء:** ULID (ULID) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

تولید ULID.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.ulid` · گروه: `utility`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.ulid",
  "name": "ULID",
  "persian_name": "ULID",
  "number": 120,
  "layer": 0,
  "phase": 192,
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای ULID را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-ULID-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-ULID-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-ULID-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-ULID-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-ULID-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-ULID-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-ULID-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-ULID-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-ULID-08`
- [9. امنیت](09-security.md) — `DOC-ENG-ULID-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-ULID-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-ULID-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-ULID-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-ULID-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-ULID-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-ULID-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-ULID-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-ULID-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-ULID-AGENT`
