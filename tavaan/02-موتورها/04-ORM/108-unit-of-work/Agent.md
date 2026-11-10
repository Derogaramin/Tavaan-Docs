# Agent.md — واحد کار (Unit of Work)

> **شناسه:** DOC-ENG-UNIT-OF-WORK-AGENT · **جزء:** واحد کار (Unit of Work) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی واحد کار است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** واحد کار (Unit of Work)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.unit-of-work`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-UNIT-OF-WORK-`
- **قرارداد:** `EngineContract`
- **گروه:** orm · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-UNIT-OF-WORK-01`, `DOC-ENG-UNIT-OF-WORK-02`, `DOC-ENG-UNIT-OF-WORK-03`, `DOC-ENG-UNIT-OF-WORK-04`, `DOC-ENG-UNIT-OF-WORK-05`, `DOC-ENG-UNIT-OF-WORK-06`, `DOC-ENG-UNIT-OF-WORK-07`, `DOC-ENG-UNIT-OF-WORK-08`, `DOC-ENG-UNIT-OF-WORK-09`, `DOC-ENG-UNIT-OF-WORK-10`, `DOC-ENG-UNIT-OF-WORK-11`, `DOC-ENG-UNIT-OF-WORK-12`, `DOC-ENG-UNIT-OF-WORK-13`, `DOC-ENG-UNIT-OF-WORK-14`, `DOC-ENG-UNIT-OF-WORK-15`, `DOC-ENG-UNIT-OF-WORK-16`, `DOC-ENG-UNIT-OF-WORK-17`، و `DOC-ENG-UNIT-OF-WORK-AGENT` (این فایل).

## وابستگی‌ها

موتور 17 — Transaction (تراکنش)، موتور 107 — Identity Map (نگاشت هویت)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.unit-of-work",
  "name": "Unit of Work",
  "persian_name": "واحد کار",
  "number": 108,
  "layer": 2,
  "phase": 300,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.transaction",
    "engine.identity-map"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی واحد کار، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-UNIT-OF-WORK-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
