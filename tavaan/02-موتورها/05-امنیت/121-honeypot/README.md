# نمای کلی ممیزی — تلهٔ عسل (Honeypot)

> **شناسه:** DOC-ENG-HONEYPOT-00 · **جزء:** تلهٔ عسل (Honeypot) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

تلهٔ ضدربات بدون کپچا.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.honeypot` · گروه: `security` · لایه: `2` · پروفایل: `shared و full` · بقا: `non-vital`

## وابستگی‌ها

موتور 38 — Request (درخواست)

## مانیفست

```json
{
  "id": "engine.honeypot",
  "name": "Honeypot",
  "persian_name": "تلهٔ عسل",
  "number": 121,
  "layer": 2,
  "phase": 375,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.request"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-HONEYPOT-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-HONEYPOT-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-HONEYPOT-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-HONEYPOT-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-HONEYPOT-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-HONEYPOT-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-HONEYPOT-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-HONEYPOT-08`
- [9. امنیت](09-security.md) — `DOC-ENG-HONEYPOT-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-HONEYPOT-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-HONEYPOT-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-HONEYPOT-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-HONEYPOT-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-HONEYPOT-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-HONEYPOT-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-HONEYPOT-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-HONEYPOT-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-HONEYPOT-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
