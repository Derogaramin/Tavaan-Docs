# نمای کلی ممیزی — شناسهٔ یکتا (UUID)

> **شناسه:** DOC-ENG-UUID-00 · **جزء:** شناسهٔ یکتا (UUID) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

تولید UUID.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.uuid` · گروه: `utility`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.uuid",
  "name": "UUID",
  "persian_name": "شناسهٔ یکتا",
  "number": 56,
  "layer": 0,
  "phase": 190,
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای شناسهٔ یکتا را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-UUID-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-UUID-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-UUID-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-UUID-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-UUID-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-UUID-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-UUID-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-UUID-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-UUID-08`
- [9. امنیت](09-security.md) — `DOC-ENG-UUID-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-UUID-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-UUID-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-UUID-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-UUID-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-UUID-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-UUID-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-UUID-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-UUID-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-UUID-AGENT`
