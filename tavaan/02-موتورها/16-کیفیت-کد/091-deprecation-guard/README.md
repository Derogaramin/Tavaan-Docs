# نمای کلی ممیزی — محافظ منسوخی (Deprecation Guard)

> **شناسه:** DOC-ENG-DEPRECATION-GUARD-00 · **جزء:** محافظ منسوخی (Deprecation Guard) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

شناسایی dynamic property/nullable ضمنی/متد deprecated.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.deprecation-guard` · گروه: `code-quality`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.deprecation-guard",
  "name": "Deprecation Guard",
  "persian_name": "محافظ منسوخی",
  "number": 91,
  "layer": 2,
  "phase": 1060,
  "group": "code-quality",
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای محافظ منسوخی را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-DEPRECATION-GUARD-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-DEPRECATION-GUARD-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-DEPRECATION-GUARD-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-DEPRECATION-GUARD-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-DEPRECATION-GUARD-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-DEPRECATION-GUARD-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-DEPRECATION-GUARD-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-DEPRECATION-GUARD-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-DEPRECATION-GUARD-08`
- [9. امنیت](09-security.md) — `DOC-ENG-DEPRECATION-GUARD-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-DEPRECATION-GUARD-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-DEPRECATION-GUARD-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-DEPRECATION-GUARD-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-DEPRECATION-GUARD-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-DEPRECATION-GUARD-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-DEPRECATION-GUARD-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-DEPRECATION-GUARD-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-DEPRECATION-GUARD-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-DEPRECATION-GUARD-AGENT`
