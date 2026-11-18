# نمای کلی ممیزی — پیش‌بارگذاری (Preload)

> **شناسه:** DOC-ENG-PRELOAD-00 · **جزء:** پیش‌بارگذاری (Preload) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

تولید فایل preload.php بر اساس مانیفست موتورهای فعال.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.preload` · گروه: `server`

## وابستگی‌ها

موتور 6 — File (فایل)

## مانیفست

```json
{
  "id": "engine.preload",
  "name": "Preload",
  "persian_name": "پیش‌بارگذاری",
  "number": 75,
  "layer": 2,
  "phase": 740,
  "group": "server",
  "profile": [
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای پیش‌بارگذاری را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-PRELOAD-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-PRELOAD-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-PRELOAD-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-PRELOAD-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-PRELOAD-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-PRELOAD-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-PRELOAD-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-PRELOAD-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-PRELOAD-08`
- [9. امنیت](09-security.md) — `DOC-ENG-PRELOAD-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-PRELOAD-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-PRELOAD-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-PRELOAD-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-PRELOAD-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-PRELOAD-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-PRELOAD-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-PRELOAD-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-PRELOAD-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-PRELOAD-AGENT`
