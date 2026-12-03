# نمای کلی ممیزی — کلاینت HTTP (Http Client)

> **شناسه:** DOC-ENG-HTTP-CLIENT-00 · **جزء:** کلاینت HTTP (Http Client) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

اجرای درخواست‌های HTTP خروجی با cURL دست‌نویس.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.http-client` · گروه: `io` · لایه: `2` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

موتور 7 — Stream (جریان)

## مانیفست

```json
{
  "id": "engine.http-client",
  "name": "Http Client",
  "persian_name": "کلاینت HTTP",
  "number": 8,
  "layer": 2,
  "phase": 70,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.stream"
  ],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-HTTP-CLIENT-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-HTTP-CLIENT-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-HTTP-CLIENT-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-HTTP-CLIENT-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-HTTP-CLIENT-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-HTTP-CLIENT-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-HTTP-CLIENT-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-HTTP-CLIENT-08`
- [9. امنیت](09-security.md) — `DOC-ENG-HTTP-CLIENT-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-HTTP-CLIENT-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-HTTP-CLIENT-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-HTTP-CLIENT-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-HTTP-CLIENT-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-HTTP-CLIENT-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-HTTP-CLIENT-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-HTTP-CLIENT-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-HTTP-CLIENT-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-HTTP-CLIENT-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
