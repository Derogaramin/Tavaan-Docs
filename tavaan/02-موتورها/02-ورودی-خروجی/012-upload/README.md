# نمای کلی ممیزی — آپلود (Upload)

> **شناسه:** DOC-ENG-UPLOAD-00 · **جزء:** آپلود (Upload) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مدیریت فایل‌های آپلودی با اعتبارسنجی MIME/اندازه و ذخیرهٔ خارج از document root.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.upload` · گروه: `io` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 6 — File (فایل)، موتور 11 — Image (تصویر)

## مانیفست

```json
{
  "id": "engine.upload",
  "name": "Upload",
  "persian_name": "آپلود",
  "number": 12,
  "layer": 2,
  "phase": 110,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file",
    "engine.image"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-UPLOAD-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-UPLOAD-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-UPLOAD-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-UPLOAD-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-UPLOAD-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-UPLOAD-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-UPLOAD-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-UPLOAD-08`
- [9. امنیت](09-security.md) — `DOC-ENG-UPLOAD-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-UPLOAD-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-UPLOAD-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-UPLOAD-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-UPLOAD-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-UPLOAD-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-UPLOAD-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-UPLOAD-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-UPLOAD-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-UPLOAD-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
