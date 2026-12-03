# نمای کلی ممیزی — تاریخ (Date)

> **شناسه:** DOC-ENG-DATE-00 · **جزء:** تاریخ (Date) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

تاریخ و زمان پایه.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.date` · گروه: `utility` · لایه: `0` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 119 — Clock (ساعت)

## مانیفست

```json
{
  "id": "engine.date",
  "name": "Date",
  "persian_name": "تاریخ",
  "number": 55,
  "layer": 0,
  "phase": 180,
  "group": "utility",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.clock"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-DATE-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-DATE-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-DATE-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-DATE-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-DATE-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-DATE-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-DATE-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-DATE-08`
- [9. امنیت](09-security.md) — `DOC-ENG-DATE-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-DATE-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-DATE-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-DATE-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-DATE-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-DATE-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-DATE-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-DATE-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-DATE-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-DATE-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
