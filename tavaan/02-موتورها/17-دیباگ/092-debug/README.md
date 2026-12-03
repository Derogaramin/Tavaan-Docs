# نمای کلی ممیزی — دیباگ (Debug)

> **شناسه:** DOC-ENG-DEBUG-00 · **جزء:** دیباگ (Debug) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

دیباگ (dump/backtrace/وضعیت Container) جایگزین Xdebug.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.debug` · گروه: `debug` · لایه: `2` · پروفایل: `dev` · بقا: `non-vital`

## وابستگی‌ها

موتور 5 — Container (کانتینر)

## مانیفست

```json
{
  "id": "engine.debug",
  "name": "Debug",
  "persian_name": "دیباگ",
  "number": 92,
  "layer": 2,
  "phase": 1070,
  "group": "debug",
  "profile": [
    "dev"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.container"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-DEBUG-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-DEBUG-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-DEBUG-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-DEBUG-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-DEBUG-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-DEBUG-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-DEBUG-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-DEBUG-08`
- [9. امنیت](09-security.md) — `DOC-ENG-DEBUG-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-DEBUG-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-DEBUG-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-DEBUG-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-DEBUG-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-DEBUG-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-DEBUG-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-DEBUG-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-DEBUG-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-DEBUG-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
