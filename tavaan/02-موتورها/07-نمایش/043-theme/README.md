# نمای کلی ممیزی — تم (Theme)

> **شناسه:** DOC-ENG-THEME-00 · **جزء:** تم (Theme) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

حل و انتخاب تم با پشتیبانی RTL و fallback از طریق parent.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.theme` · گروه: `presentation` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 42 — View (نما)

## مانیفست

```json
{
  "id": "engine.theme",
  "name": "Theme",
  "persian_name": "تم",
  "number": 43,
  "layer": 2,
  "phase": 550,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.view"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-THEME-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-THEME-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-THEME-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-THEME-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-THEME-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-THEME-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-THEME-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-THEME-08`
- [9. امنیت](09-security.md) — `DOC-ENG-THEME-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-THEME-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-THEME-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-THEME-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-THEME-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-THEME-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-THEME-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-THEME-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-THEME-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-THEME-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
