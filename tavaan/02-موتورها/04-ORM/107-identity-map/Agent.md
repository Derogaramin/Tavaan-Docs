# Agent.md — نگاشت هویت (Identity Map)

> **شناسه:** DOC-ENG-IDENTITY-MAP-AGENT · **جزء:** نگاشت هویت (Identity Map) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی نگاشت هویت است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** نگاشت هویت (Identity Map)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.identity-map`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-IDENTITY-MAP-`
- **قرارداد:** `EngineContract`
- **گروه:** orm · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-IDENTITY-MAP-01`, `DOC-ENG-IDENTITY-MAP-02`, `DOC-ENG-IDENTITY-MAP-03`, `DOC-ENG-IDENTITY-MAP-04`, `DOC-ENG-IDENTITY-MAP-05`, `DOC-ENG-IDENTITY-MAP-06`, `DOC-ENG-IDENTITY-MAP-07`, `DOC-ENG-IDENTITY-MAP-08`, `DOC-ENG-IDENTITY-MAP-09`, `DOC-ENG-IDENTITY-MAP-10`, `DOC-ENG-IDENTITY-MAP-11`, `DOC-ENG-IDENTITY-MAP-12`, `DOC-ENG-IDENTITY-MAP-13`, `DOC-ENG-IDENTITY-MAP-14`, `DOC-ENG-IDENTITY-MAP-15`, `DOC-ENG-IDENTITY-MAP-16`, `DOC-ENG-IDENTITY-MAP-17`، و `DOC-ENG-IDENTITY-MAP-AGENT` (این فایل).

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.identity-map",
  "name": "Identity Map",
  "persian_name": "نگاشت هویت",
  "number": 107,
  "layer": 2,
  "phase": 290,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.orm-core"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی نگاشت هویت، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-IDENTITY-MAP-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
