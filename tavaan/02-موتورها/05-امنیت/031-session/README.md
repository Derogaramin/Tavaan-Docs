# نمای کلی ممیزی — نشست (Session)

> **شناسه:** DOC-ENG-SESSION-00 · **جزء:** نشست (Session) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مدیریت نشست با درایورهای امن و چرخش شناسه.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.session` · گروه: `security`

## وابستگی‌ها

موتور 62 — Cache (کش)

## مانیفست

```json
{
  "id": "engine.session",
  "name": "Session",
  "persian_name": "نشست",
  "number": 31,
  "layer": 2,
  "phase": 400,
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای نشست را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-SESSION-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-SESSION-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-SESSION-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-SESSION-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-SESSION-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-SESSION-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-SESSION-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-SESSION-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-SESSION-08`
- [9. امنیت](09-security.md) — `DOC-ENG-SESSION-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-SESSION-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-SESSION-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-SESSION-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-SESSION-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-SESSION-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-SESSION-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-SESSION-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-SESSION-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-SESSION-AGENT`
