# نمای کلی ممیزی — درخواست (Request)

> **شناسه:** DOC-ENG-REQUEST-00 · **جزء:** درخواست (Request) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

تجزیهٔ درخواست HTTP.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.request` · گروه: `presentation` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.request",
  "name": "Request",
  "persian_name": "درخواست",
  "number": 38,
  "layer": 2,
  "phase": 500,
  "group": "presentation",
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

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-REQUEST-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-REQUEST-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-REQUEST-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-REQUEST-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-REQUEST-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-REQUEST-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-REQUEST-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-REQUEST-08`
- [9. امنیت](09-security.md) — `DOC-ENG-REQUEST-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-REQUEST-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-REQUEST-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-REQUEST-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-REQUEST-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-REQUEST-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-REQUEST-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-REQUEST-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-REQUEST-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-REQUEST-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
