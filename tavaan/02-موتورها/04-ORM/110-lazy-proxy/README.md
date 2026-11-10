# نمای کلی ممیزی — پراکسی تنبل (Lazy Proxy)

> **شناسه:** DOC-ENG-LAZY-PROXY-00 · **جزء:** پراکسی تنبل (Lazy Proxy) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

بارگذاری تنبل رابطه‌ها با ReflectionClass::newLazyGhost.

## قرارداد

`EngineContract` · شناسهٔ مانیفست: `engine.lazy-proxy` · گروه: `orm`

## وابستگی‌ها

موتور 109 — Relationship Manager (مدیر رابطه)

## مانیفست

```json
{
  "id": "engine.lazy-proxy",
  "name": "Lazy Proxy",
  "persian_name": "پراکسی تنبل",
  "number": 110,
  "layer": 2,
  "phase": 320,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.relationship-manager"
  ],
  "swappable": false
}
```

## ساختار ممیزی

این پوشه، ۱۷ جنبهٔ ممیزی عملیاتی برای پراکسی تنبل را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-LAZY-PROXY-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد. این پوشه مستقل است و می‌تواند به مخزن اختصاصی خود استخراج شود.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-LAZY-PROXY-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-LAZY-PROXY-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-LAZY-PROXY-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-LAZY-PROXY-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-LAZY-PROXY-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-LAZY-PROXY-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-LAZY-PROXY-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-LAZY-PROXY-08`
- [9. امنیت](09-security.md) — `DOC-ENG-LAZY-PROXY-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-LAZY-PROXY-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-LAZY-PROXY-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-LAZY-PROXY-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-LAZY-PROXY-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-LAZY-PROXY-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-LAZY-PROXY-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-LAZY-PROXY-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-LAZY-PROXY-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-LAZY-PROXY-AGENT`
