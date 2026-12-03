# نمای کلی ممیزی — اجراکنندهٔ تست (Test Runner)

> **شناسه:** DOC-ENG-TEST-RUNNER-00 · **جزء:** اجراکنندهٔ تست (Test Runner) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

اجرای تست بومی واحد/یکپارچه/معماری/امنیتی (جایگزین PHPUnit).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.test-runner` · گروه: `testing` · لایه: `1` · پروفایل: `shared و full` · بقا: `non-vital`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.test-runner",
  "name": "Test Runner",
  "persian_name": "اجراکنندهٔ تست",
  "number": 85,
  "layer": 1,
  "phase": 1000,
  "group": "testing",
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

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-TEST-RUNNER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-TEST-RUNNER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-TEST-RUNNER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-TEST-RUNNER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-TEST-RUNNER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-TEST-RUNNER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-TEST-RUNNER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-TEST-RUNNER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-TEST-RUNNER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-TEST-RUNNER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-TEST-RUNNER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-TEST-RUNNER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-TEST-RUNNER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-TEST-RUNNER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-TEST-RUNNER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-TEST-RUNNER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-TEST-RUNNER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-TEST-RUNNER-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
