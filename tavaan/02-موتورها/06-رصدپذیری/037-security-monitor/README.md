# نمای کلی ممیزی — پایش امنیت (Security Monitor)

> **شناسه:** DOC-ENG-SECURITY-MONITOR-00 · **جزء:** پایش امنیت (Security Monitor) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

رصد امنیت سرور با آداپتور محیطی (عمیق‌تر در full).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.security-monitor` · گروه: `observability`

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## مانیفست

```json
{
  "id": "engine.security-monitor",
  "name": "Security Monitor",
  "persian_name": "پایش امنیت",
  "number": 37,
  "layer": 2,
  "phase": 490,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.config"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای پایش امنیت را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-SECURITY-MONITOR-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-SECURITY-MONITOR-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-SECURITY-MONITOR-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-SECURITY-MONITOR-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-SECURITY-MONITOR-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-SECURITY-MONITOR-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-SECURITY-MONITOR-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-SECURITY-MONITOR-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-SECURITY-MONITOR-08`
- [9. امنیت](09-security.md) — `DOC-ENG-SECURITY-MONITOR-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-SECURITY-MONITOR-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-SECURITY-MONITOR-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-SECURITY-MONITOR-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-SECURITY-MONITOR-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-SECURITY-MONITOR-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-SECURITY-MONITOR-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-SECURITY-MONITOR-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-SECURITY-MONITOR-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-SECURITY-MONITOR-AGENT`
