# نمای کلی ممیزی — پیکربندی (Config)

> **شناسه:** DOC-ENG-CONFIG-00 · **جزء:** پیکربندی (Config) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

تجمیع و اعتبارسنجی پیکربندی چندمنبعی (فایل، محیط، مانیفست).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.config` · گروه: `kernel` · لایه: `1` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 3 — Environment (محیط)

## مانیفست

```json
{
  "id": "engine.config",
  "name": "Config",
  "persian_name": "پیکربندی",
  "number": 4,
  "layer": 1,
  "phase": 30,
  "group": "kernel",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.environment"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-CONFIG-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-CONFIG-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-CONFIG-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-CONFIG-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-CONFIG-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-CONFIG-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-CONFIG-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-CONFIG-08`
- [9. امنیت](09-security.md) — `DOC-ENG-CONFIG-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-CONFIG-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-CONFIG-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-CONFIG-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-CONFIG-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-CONFIG-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-CONFIG-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-CONFIG-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-CONFIG-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-CONFIG-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
