# نمای کلی ممیزی — ثبت‌گر (Logger)

> **شناسه:** DOC-ENG-LOGGER-00 · **جزء:** ثبت‌گر (Logger) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

ثبت لاگ امن (بدون Secrets) با چرخش و ساختار استاندارد.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.logger` · گروه: `observability` · لایه: `1` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 6 — File (فایل)

## مانیفست

```json
{
  "id": "engine.logger",
  "name": "Logger",
  "persian_name": "ثبت‌گر",
  "number": 33,
  "layer": 1,
  "phase": 450,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-LOGGER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-LOGGER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-LOGGER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-LOGGER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-LOGGER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-LOGGER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-LOGGER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-LOGGER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-LOGGER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-LOGGER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-LOGGER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-LOGGER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-LOGGER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-LOGGER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-LOGGER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-LOGGER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-LOGGER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-LOGGER-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
