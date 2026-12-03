# نمای کلی ممیزی — صندوق خروجی (Outbox)

> **شناسه:** DOC-ENG-OUTBOX-00 · **جزء:** صندوق خروجی (Outbox) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

الگوی Outbox برای انتشار قابل‌اتکای رویداد.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.outbox` · گروه: `queue` · لایه: `2` · پروفایل: `shared و full` · بقا: `non-vital`

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)، موتور 71 — Event Bus (اتوبوس رویداد)

## مانیفست

```json
{
  "id": "engine.outbox",
  "name": "Outbox",
  "persian_name": "صندوق خروجی",
  "number": 70,
  "layer": 2,
  "phase": 680,
  "group": "queue",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.database",
    "engine.event-bus"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-OUTBOX-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-OUTBOX-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-OUTBOX-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-OUTBOX-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-OUTBOX-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-OUTBOX-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-OUTBOX-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-OUTBOX-08`
- [9. امنیت](09-security.md) — `DOC-ENG-OUTBOX-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-OUTBOX-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-OUTBOX-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-OUTBOX-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-OUTBOX-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-OUTBOX-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-OUTBOX-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-OUTBOX-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-OUTBOX-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-OUTBOX-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
