# نمای کلی ممیزی — ترجمه (Translation)

> **شناسه:** DOC-ENG-TRANSLATION-00 · **جزء:** ترجمه (Translation) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

ترجمهٔ پیام‌های دوزبانه.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.translation` · گروه: `localization` · لایه: `1` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 6 — File (فایل)

## مانیفست

```json
{
  "id": "engine.translation",
  "name": "Translation",
  "persian_name": "ترجمه",
  "number": 96,
  "layer": 1,
  "phase": 1110,
  "group": "localization",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-TRANSLATION-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-TRANSLATION-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-TRANSLATION-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-TRANSLATION-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-TRANSLATION-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-TRANSLATION-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-TRANSLATION-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-TRANSLATION-08`
- [9. امنیت](09-security.md) — `DOC-ENG-TRANSLATION-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-TRANSLATION-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-TRANSLATION-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-TRANSLATION-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-TRANSLATION-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-TRANSLATION-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-TRANSLATION-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-TRANSLATION-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-TRANSLATION-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-TRANSLATION-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
