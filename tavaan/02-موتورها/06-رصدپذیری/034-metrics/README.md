# نمای کلی ممیزی — معیارها (Metrics)

> **شناسه:** DOC-ENG-METRICS-00 · **جزء:** معیارها (Metrics) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

جمع‌آوری معیارهای عملکرد (زمان/خطا/cache hit).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.metrics` · گروه: `observability` · لایه: `2` · پروفایل: `shared و full` · بقا: `non-vital`

## وابستگی‌ها

موتور 62 — Cache (کش)

## مانیفست

```json
{
  "id": "engine.metrics",
  "name": "Metrics",
  "persian_name": "معیارها",
  "number": 34,
  "layer": 2,
  "phase": 460,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.cache"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-METRICS-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-METRICS-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-METRICS-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-METRICS-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-METRICS-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-METRICS-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-METRICS-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-METRICS-08`
- [9. امنیت](09-security.md) — `DOC-ENG-METRICS-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-METRICS-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-METRICS-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-METRICS-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-METRICS-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-METRICS-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-METRICS-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-METRICS-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-METRICS-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-METRICS-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
