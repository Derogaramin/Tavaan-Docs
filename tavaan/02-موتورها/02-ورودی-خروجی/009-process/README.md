# نمای کلی ممیزی — فرایند (Process)

> **شناسه:** DOC-ENG-PROCESS-00 · **جزء:** فرایند (Process) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

اجرای فرایند خارجی با آداپتور Native و Disabled (برای disable_functions).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.process` · گروه: `io`

## وابستگی‌ها

موتور 7 — Stream (جریان)

## مانیفست

```json
{
  "id": "engine.process",
  "name": "Process",
  "persian_name": "فرایند",
  "number": 9,
  "layer": 2,
  "phase": 80,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.stream"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای فرایند را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-PROCESS-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-PROCESS-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-PROCESS-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-PROCESS-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-PROCESS-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-PROCESS-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-PROCESS-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-PROCESS-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-PROCESS-08`
- [9. امنیت](09-security.md) — `DOC-ENG-PROCESS-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-PROCESS-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-PROCESS-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-PROCESS-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-PROCESS-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-PROCESS-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-PROCESS-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-PROCESS-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-PROCESS-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-PROCESS-AGENT`
