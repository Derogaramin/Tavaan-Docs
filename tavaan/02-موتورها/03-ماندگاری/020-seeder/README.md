# نمای کلی ممیزی — دادهٔ اولیه (Seeder)

> **شناسه:** DOC-ENG-SEEDER-00 · **جزء:** دادهٔ اولیه (Seeder) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

بارگذاری داده‌های اولیه (seeding).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.seeder` · گروه: `persistence`

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## مانیفست

```json
{
  "id": "engine.seeder",
  "name": "Seeder",
  "persian_name": "دادهٔ اولیه",
  "number": 20,
  "layer": 2,
  "phase": 260,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.database"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای دادهٔ اولیه را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-SEEDER-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-SEEDER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-SEEDER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-SEEDER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-SEEDER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-SEEDER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-SEEDER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-SEEDER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-SEEDER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-SEEDER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-SEEDER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-SEEDER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-SEEDER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-SEEDER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-SEEDER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-SEEDER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-SEEDER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-SEEDER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-SEEDER-AGENT`
