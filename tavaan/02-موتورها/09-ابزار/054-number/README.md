# نمای کلی ممیزی — عدد (Number)

> **شناسه:** DOC-ENG-NUMBER-00 · **جزء:** عدد (Number) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

قالب‌دهی عدد.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.number` · گروه: `utility` · لایه: `0` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.number",
  "name": "Number",
  "persian_name": "عدد",
  "number": 54,
  "layer": 0,
  "phase": 170,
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

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-NUMBER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-NUMBER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-NUMBER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-NUMBER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-NUMBER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-NUMBER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-NUMBER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-NUMBER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-NUMBER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-NUMBER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-NUMBER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-NUMBER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-NUMBER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-NUMBER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-NUMBER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-NUMBER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-NUMBER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-NUMBER-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
