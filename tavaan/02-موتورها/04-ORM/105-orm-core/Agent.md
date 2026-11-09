# Agent.md — هستهٔ ORM (ORM Core)

> **شناسه:** DOC-ENG-ORM-CORE-AGENT · **جزء:** هستهٔ ORM (ORM Core) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی هستهٔ ORM است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** هستهٔ ORM (ORM Core)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.orm-core`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-ORM-CORE-`
- **قرارداد:** `EngineContract`
- **گروه:** orm · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-ORM-CORE-01`, `DOC-ENG-ORM-CORE-02`, `DOC-ENG-ORM-CORE-03`, `DOC-ENG-ORM-CORE-04`, `DOC-ENG-ORM-CORE-05`, `DOC-ENG-ORM-CORE-06`, `DOC-ENG-ORM-CORE-07`, `DOC-ENG-ORM-CORE-08`, `DOC-ENG-ORM-CORE-09`, `DOC-ENG-ORM-CORE-10`, `DOC-ENG-ORM-CORE-11`, `DOC-ENG-ORM-CORE-12`, `DOC-ENG-ORM-CORE-13`, `DOC-ENG-ORM-CORE-14`, `DOC-ENG-ORM-CORE-15`, `DOC-ENG-ORM-CORE-16`, `DOC-ENG-ORM-CORE-17`، و `DOC-ENG-ORM-CORE-AGENT` (این فایل).

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)، موتور 15 — Query Builder (سازندهٔ کوئری)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.orm-core",
  "name": "ORM Core",
  "persian_name": "هستهٔ ORM",
  "number": 105,
  "layer": 2,
  "phase": 270,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.database",
    "engine.query-builder"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی هستهٔ ORM، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-ORM-CORE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
