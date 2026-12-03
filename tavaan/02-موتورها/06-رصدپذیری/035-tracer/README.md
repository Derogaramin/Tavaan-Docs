# نمای کلی ممیزی — ردیاب (Tracer)

> **شناسه:** DOC-ENG-TRACER-00 · **جزء:** ردیاب (Tracer) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

ردیابی توزیع‌شده.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.tracer` · گروه: `observability` · لایه: `2` · پروفایل: `shared و full` · بقا: `non-vital`

## وابستگی‌ها

موتور 33 — Logger (ثبت‌گر)

## مانیفست

```json
{
  "id": "engine.tracer",
  "name": "Tracer",
  "persian_name": "ردیاب",
  "number": 35,
  "layer": 2,
  "phase": 470,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.logger"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-TRACER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-TRACER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-TRACER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-TRACER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-TRACER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-TRACER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-TRACER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-TRACER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-TRACER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-TRACER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-TRACER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-TRACER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-TRACER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-TRACER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-TRACER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-TRACER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-TRACER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-TRACER-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
