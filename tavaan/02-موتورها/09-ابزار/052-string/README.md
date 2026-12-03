# نمای کلی ممیزی — رشته (String)

> **شناسه:** DOC-ENG-STRING-00 · **جزء:** رشته (String) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

دستکاری رشتهٔ پایه.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.string` · گروه: `utility` · لایه: `0` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.string",
  "name": "String",
  "persian_name": "رشته",
  "number": 52,
  "layer": 0,
  "phase": 150,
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

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-STRING-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-STRING-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-STRING-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-STRING-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-STRING-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-STRING-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-STRING-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-STRING-08`
- [9. امنیت](09-security.md) — `DOC-ENG-STRING-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-STRING-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-STRING-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-STRING-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-STRING-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-STRING-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-STRING-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-STRING-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-STRING-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-STRING-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
