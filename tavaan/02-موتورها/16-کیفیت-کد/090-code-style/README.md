# نمای کلی ممیزی — سبک کد (Code Style)

> **شناسه:** DOC-ENG-CODE-STYLE-00 · **جزء:** سبک کد (Code Style) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

فرمت‌دهی PSR-12 و اصلاح خودکار (جایگزین PHP CS Fixer).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.code-style` · گروه: `code-quality` · لایه: `2` · پروفایل: `shared و full` · بقا: `non-vital`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.code-style",
  "name": "Code Style",
  "persian_name": "سبک کد",
  "number": 90,
  "layer": 2,
  "phase": 1050,
  "group": "code-quality",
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

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-CODE-STYLE-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-CODE-STYLE-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-CODE-STYLE-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-CODE-STYLE-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-CODE-STYLE-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-CODE-STYLE-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-CODE-STYLE-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-CODE-STYLE-08`
- [9. امنیت](09-security.md) — `DOC-ENG-CODE-STYLE-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-CODE-STYLE-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-CODE-STYLE-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-CODE-STYLE-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-CODE-STYLE-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-CODE-STYLE-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-CODE-STYLE-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-CODE-STYLE-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-CODE-STYLE-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-CODE-STYLE-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
