# نمای کلی ممیزی — رمزنگاری (Encryption)

> **شناسه:** DOC-ENG-ENCRYPTION-00 · **جزء:** رمزنگاری (Encryption) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

رمزنگاری و رمزگشایی (AES-256-GCM).

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.encryption` · گروه: `security` · لایه: `1` · پروفایل: `shared و full` · بقا: `vital`

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## مانیفست

```json
{
  "id": "engine.encryption",
  "name": "Encryption",
  "persian_name": "رمزنگاری",
  "number": 21,
  "layer": 1,
  "phase": 300,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": false
}
```

## استقلال

این پوشه **مستقل** است: تعریف، قرارداد، رفتار، پیکربندی، امنیت، خطا، تست، مثال و معیار پذیرش را در خود دارد و می‌تواند به مخزن اختصاصی استخراج شود و در پروژه‌ای غیر از فریمورک Tavaan به‌کار رود. وابستگی‌ها فقط از طریق قراردادشان حل می‌شوند.

## ساختار ممیزی (۱۷ جنبه + مکمل)

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-ENCRYPTION-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-ENCRYPTION-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-ENCRYPTION-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-ENCRYPTION-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-ENCRYPTION-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-ENCRYPTION-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-ENCRYPTION-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-ENCRYPTION-08`
- [9. امنیت](09-security.md) — `DOC-ENG-ENCRYPTION-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-ENCRYPTION-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-ENCRYPTION-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-ENCRYPTION-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-ENCRYPTION-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-ENCRYPTION-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-ENCRYPTION-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-ENCRYPTION-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-ENCRYPTION-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-ENCRYPTION-AGENT`

## چک‌لیست سریع پذیرش

- [ ] قرارداد با امضای دقیق پیاده‌سازی شده.
- [ ] چرخهٔ عمر کامل.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.
