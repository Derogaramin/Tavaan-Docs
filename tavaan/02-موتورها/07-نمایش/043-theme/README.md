# نمای کلی ممیزی — تم (Theme)

> **شناسه:** DOC-ENG-THEME-00 · **جزء:** تم (Theme) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

حل و انتخاب تم با پشتیبانی RTL و fallback از طریق parent.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.theme` · گروه: `presentation`

## وابستگی‌ها

موتور 42 — View (نما)

## مانیفست

```json
{
  "id": "engine.theme",
  "name": "Theme",
  "persian_name": "تم",
  "number": 43,
  "layer": 2,
  "phase": 550,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.view"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای تم را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-THEME-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-THEME-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-THEME-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-THEME-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-THEME-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-THEME-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-THEME-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-THEME-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-THEME-08`
- [9. امنیت](09-security.md) — `DOC-ENG-THEME-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-THEME-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-THEME-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-THEME-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-THEME-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-THEME-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-THEME-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-THEME-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-THEME-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-THEME-AGENT`
