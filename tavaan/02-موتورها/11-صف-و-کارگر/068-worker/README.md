# نمای کلی ممیزی — کارگر (Worker)

> **شناسه:** DOC-ENG-WORKER-00 · **جزء:** کارگر (Worker) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

مصرف‌کنندهٔ صف با حلقهٔ دائمی (Worker Runtime)؛ تنها موتور لایهٔ ۳ خارج از Coordinatorها.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.worker` · گروه: `queue` · لایه: `3` · پروفایل: `full` · بقا: `non-vital`

## وابستگی‌ها

موتور 67 — Queue (صف)

## مانیفست

```json
{
  "id": "engine.worker",
  "name": "Worker",
  "persian_name": "کارگر",
  "number": 68,
  "layer": 3,
  "phase": 660,
  "group": "queue",
  "profile": [
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.queue"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-WORKER-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-WORKER-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-WORKER-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-WORKER-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-WORKER-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-WORKER-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-WORKER-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-WORKER-08`
- [9. امنیت](09-security.md) — `DOC-ENG-WORKER-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-WORKER-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-WORKER-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-WORKER-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-WORKER-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-WORKER-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-WORKER-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-WORKER-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-WORKER-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-WORKER-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
