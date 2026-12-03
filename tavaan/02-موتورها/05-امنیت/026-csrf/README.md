# نمای کلی ممیزی — محافظت CSRF (CSRF)

> **شناسه:** DOC-ENG-CSRF-00 · **جزء:** محافظت CSRF (CSRF) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

تولید و اعتبارسنجی توکن CSRF.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.csrf` · گروه: `security` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 31 — Session (نشست)

## مانیفست

```json
{
  "id": "engine.csrf",
  "name": "CSRF",
  "persian_name": "محافظت CSRF",
  "number": 26,
  "layer": 2,
  "phase": 350,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.session"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-CSRF-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-CSRF-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-CSRF-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-CSRF-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-CSRF-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-CSRF-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-CSRF-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-CSRF-08`
- [9. امنیت](09-security.md) — `DOC-ENG-CSRF-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-CSRF-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-CSRF-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-CSRF-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-CSRF-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-CSRF-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-CSRF-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-CSRF-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-CSRF-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-CSRF-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
