# نمای کلی ممیزی — XML (XML)

> **شناسه:** DOC-ENG-XML-00 · **جزء:** XML (XML) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

پردازش XML.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.xml` · گروه: `utility` · لایه: `1` · پروفایل: `shared و full` · بقا: `non-vital`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.xml",
  "name": "XML",
  "persian_name": "XML",
  "number": 61,
  "layer": 1,
  "phase": 202,
  "group": "utility",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-XML-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-XML-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-XML-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-XML-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-XML-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-XML-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-XML-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-XML-08`
- [9. امنیت](09-security.md) — `DOC-ENG-XML-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-XML-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-XML-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-XML-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-XML-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-XML-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-XML-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-XML-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-XML-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-XML-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
