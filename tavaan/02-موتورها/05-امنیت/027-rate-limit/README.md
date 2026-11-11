# نمای کلی ممیزی — محدودیت نرخ (Rate Limit)

> **شناسه:** DOC-ENG-RATE-LIMIT-00 · **جزء:** محدودیت نرخ (Rate Limit) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

محدودیت نرخ درخواست/ورود (ضد Brute Force).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.rate-limit` · گروه: `security`

## وابستگی‌ها

موتور 62 — Cache (کش)

## مانیفست

```json
{
  "id": "engine.rate-limit",
  "name": "Rate Limit",
  "persian_name": "محدودیت نرخ",
  "number": 27,
  "layer": 2,
  "phase": 360,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.cache"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای محدودیت نرخ را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-RATE-LIMIT-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-RATE-LIMIT-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-RATE-LIMIT-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-RATE-LIMIT-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-RATE-LIMIT-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-RATE-LIMIT-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-RATE-LIMIT-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-RATE-LIMIT-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-RATE-LIMIT-08`
- [9. امنیت](09-security.md) — `DOC-ENG-RATE-LIMIT-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-RATE-LIMIT-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-RATE-LIMIT-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-RATE-LIMIT-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-RATE-LIMIT-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-RATE-LIMIT-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-RATE-LIMIT-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-RATE-LIMIT-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-RATE-LIMIT-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-RATE-LIMIT-AGENT`
