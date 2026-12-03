# نمای کلی ممیزی — رد ممیزی (Audit Trail)

> **شناسه:** DOC-ENG-AUDIT-TRAIL-00 · **جزء:** رد ممیزی (Audit Trail) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

ممیزی زنجیره‌ای (chain-linked) تصمیم‌های حساس.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.audit-trail` · گروه: `observability` · لایه: `2` · پروفایل: `shared و full` · بقا: `non-vital`

## وابستگی‌ها

موتور 33 — Logger (ثبت‌گر)، موتور 30 — Audit (ممیزی)

## مانیفست

```json
{
  "id": "engine.audit-trail",
  "name": "Audit Trail",
  "persian_name": "رد ممیزی",
  "number": 36,
  "layer": 2,
  "phase": 480,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.logger",
    "engine.audit"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-AUDIT-TRAIL-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-AUDIT-TRAIL-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-AUDIT-TRAIL-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-AUDIT-TRAIL-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-AUDIT-TRAIL-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-AUDIT-TRAIL-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-AUDIT-TRAIL-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-AUDIT-TRAIL-08`
- [9. امنیت](09-security.md) — `DOC-ENG-AUDIT-TRAIL-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-AUDIT-TRAIL-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-AUDIT-TRAIL-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-AUDIT-TRAIL-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-AUDIT-TRAIL-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-AUDIT-TRAIL-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-AUDIT-TRAIL-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-AUDIT-TRAIL-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-AUDIT-TRAIL-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-AUDIT-TRAIL-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
