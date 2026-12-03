# نمای کلی ممیزی — پورت سرور (Server Port)

> **شناسه:** DOC-ENG-SERVER-PORT-00 · **جزء:** پورت سرور (Server Port) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

انتزاع وب‌سرور (Apache/Nginx/Built-in).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.server-port` · گروه: `server` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## مانیفست

```json
{
  "id": "engine.server-port",
  "name": "Server Port",
  "persian_name": "پورت سرور",
  "number": 74,
  "layer": 2,
  "phase": 730,
  "group": "server",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.config"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-SERVER-PORT-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-SERVER-PORT-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-SERVER-PORT-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-SERVER-PORT-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-SERVER-PORT-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-SERVER-PORT-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-SERVER-PORT-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-SERVER-PORT-08`
- [9. امنیت](09-security.md) — `DOC-ENG-SERVER-PORT-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-SERVER-PORT-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-SERVER-PORT-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-SERVER-PORT-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-SERVER-PORT-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-SERVER-PORT-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-SERVER-PORT-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-SERVER-PORT-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-SERVER-PORT-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-SERVER-PORT-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
