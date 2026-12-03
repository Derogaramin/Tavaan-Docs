# نمای کلی ممیزی — میان‌افزار (Middleware)

> **شناسه:** DOC-ENG-MIDDLEWARE-00 · **جزء:** میان‌افزار (Middleware) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

خط لولهٔ میان‌افزار، CORS و Security Headers.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.middleware` · گروه: `presentation` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 38 — Request (درخواست)، موتور 39 — Response (پاسخ)

## مانیفست

```json
{
  "id": "engine.middleware",
  "name": "Middleware",
  "persian_name": "میان‌افزار",
  "number": 40,
  "layer": 2,
  "phase": 520,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.request",
    "engine.response"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-MIDDLEWARE-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-MIDDLEWARE-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-MIDDLEWARE-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-MIDDLEWARE-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-MIDDLEWARE-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-MIDDLEWARE-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-MIDDLEWARE-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-MIDDLEWARE-08`
- [9. امنیت](09-security.md) — `DOC-ENG-MIDDLEWARE-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-MIDDLEWARE-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-MIDDLEWARE-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-MIDDLEWARE-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-MIDDLEWARE-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-MIDDLEWARE-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-MIDDLEWARE-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-MIDDLEWARE-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-MIDDLEWARE-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-MIDDLEWARE-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
