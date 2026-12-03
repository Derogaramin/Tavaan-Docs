# نمای کلی ممیزی — رشتهٔ فارسی (Persian String)

> **شناسه:** DOC-ENG-PERSIAN-STRING-00 · **جزء:** رشتهٔ فارسی (Persian String) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

دستکاری متن فارسی، مرتب‌سازی و جستجوی فارسی.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.persian-string` · گروه: `persian-first` · لایه: `0` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 52 — String (رشته)

## مانیفست

```json
{
  "id": "engine.persian-string",
  "name": "Persian String",
  "persian_name": "رشتهٔ فارسی",
  "number": 79,
  "layer": 0,
  "phase": 820,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.string"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-PERSIAN-STRING-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-PERSIAN-STRING-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-PERSIAN-STRING-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-PERSIAN-STRING-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-PERSIAN-STRING-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-PERSIAN-STRING-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-PERSIAN-STRING-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-PERSIAN-STRING-08`
- [9. امنیت](09-security.md) — `DOC-ENG-PERSIAN-STRING-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-PERSIAN-STRING-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-PERSIAN-STRING-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-PERSIAN-STRING-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-PERSIAN-STRING-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-PERSIAN-STRING-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-PERSIAN-STRING-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-PERSIAN-STRING-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-PERSIAN-STRING-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-PERSIAN-STRING-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
