# نمای کلی ممیزی — پیامک فارسی (Persian SMS)

> **شناسه:** DOC-ENG-PERSIAN-SMS-00 · **جزء:** پیامک فارسی (Persian SMS) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

ارائه‌دهندگان SMS ایرانی (کاوه‌نگار، ملی‌پیامک، فراز‌اسمس و …) و پیام دوزبانه.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.persian-sms` · گروه: `persian-first` · لایه: `2` · پروفایل: `shared و full` · بقا: `non-vital`

## وابستگی‌ها

موتور 8 — Http Client (کلاینت HTTP)

## مانیفست

```json
{
  "id": "engine.persian-sms",
  "name": "Persian SMS",
  "persian_name": "پیامک فارسی",
  "number": 82,
  "layer": 2,
  "phase": 850,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.http-client"
  ],
  "swappable": true
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-PERSIAN-SMS-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-PERSIAN-SMS-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-PERSIAN-SMS-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-PERSIAN-SMS-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-PERSIAN-SMS-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-PERSIAN-SMS-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-PERSIAN-SMS-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-PERSIAN-SMS-08`
- [9. امنیت](09-security.md) — `DOC-ENG-PERSIAN-SMS-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-PERSIAN-SMS-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-PERSIAN-SMS-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-PERSIAN-SMS-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-PERSIAN-SMS-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-PERSIAN-SMS-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-PERSIAN-SMS-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-PERSIAN-SMS-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-PERSIAN-SMS-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-PERSIAN-SMS-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
