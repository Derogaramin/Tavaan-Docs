# نمای کلی ممیزی — هماهنگ‌کنندهٔ مانیفست (Manifest Coordinator)

> **شناسه:** DOC-ENG-MANIFEST-COORDINATOR-00 · **جزء:** هماهنگ‌کنندهٔ مانیفست (Manifest Coordinator) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

کشف، اعتبارسنجی چهارسطحی و ثبت مانیفست‌ها و کش.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.manifest-coordinator` · گروه: `orchestration` · لایه: `3` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 6 — File (فایل)، موتور 4 — Config (پیکربندی)

## مانیفست

```json
{
  "id": "engine.manifest-coordinator",
  "name": "Manifest Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ مانیفست",
  "number": 49,
  "layer": 3,
  "phase": 940,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file",
    "engine.config"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-MANIFEST-COORDINATOR-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-MANIFEST-COORDINATOR-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-MANIFEST-COORDINATOR-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-MANIFEST-COORDINATOR-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-MANIFEST-COORDINATOR-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-MANIFEST-COORDINATOR-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-MANIFEST-COORDINATOR-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-MANIFEST-COORDINATOR-08`
- [9. امنیت](09-security.md) — `DOC-ENG-MANIFEST-COORDINATOR-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-MANIFEST-COORDINATOR-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-MANIFEST-COORDINATOR-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-MANIFEST-COORDINATOR-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-MANIFEST-COORDINATOR-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-MANIFEST-COORDINATOR-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-MANIFEST-COORDINATOR-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-MANIFEST-COORDINATOR-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-MANIFEST-COORDINATOR-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-MANIFEST-COORDINATOR-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
