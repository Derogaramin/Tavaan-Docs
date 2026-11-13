# نمای کلی ممیزی — مسیریاب (Router)

> **شناسه:** DOC-ENG-ROUTER-00 · **جزء:** مسیریاب (Router) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مسیریابی، گروه‌بندی، نام‌گذاری و قید مسیر.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.router` · گروه: `presentation`

## وابستگی‌ها

موتور 38 — Request (درخواست)

## مانیفست

```json
{
  "id": "engine.router",
  "name": "Router",
  "persian_name": "مسیریاب",
  "number": 41,
  "layer": 2,
  "phase": 530,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.request"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای مسیریاب را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-ROUTER-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-ROUTER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-ROUTER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-ROUTER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-ROUTER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-ROUTER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-ROUTER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-ROUTER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-ROUTER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-ROUTER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-ROUTER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-ROUTER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-ROUTER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-ROUTER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-ROUTER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-ROUTER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-ROUTER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-ROUTER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-ROUTER-AGENT`
