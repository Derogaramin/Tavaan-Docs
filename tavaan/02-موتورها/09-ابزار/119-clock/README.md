# نمای کلی ممیزی — ساعت (Clock)

> **شناسه:** DOC-ENG-CLOCK-00 · **جزء:** ساعت (Clock) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

انتزاع زمان برای تست‌پذیری.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.clock` · گروه: `utility`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.clock",
  "name": "Clock",
  "persian_name": "ساعت",
  "number": 119,
  "layer": 0,
  "phase": 185,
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

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای ساعت را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-CLOCK-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-CLOCK-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-CLOCK-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-CLOCK-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-CLOCK-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-CLOCK-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-CLOCK-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-CLOCK-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-CLOCK-08`
- [9. امنیت](09-security.md) — `DOC-ENG-CLOCK-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-CLOCK-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-CLOCK-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-CLOCK-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-CLOCK-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-CLOCK-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-CLOCK-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-CLOCK-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-CLOCK-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-CLOCK-AGENT`
