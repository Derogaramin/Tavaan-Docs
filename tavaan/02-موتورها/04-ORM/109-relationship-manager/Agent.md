# Agent.md — مدیر رابطه (Relationship Manager)

> **شناسه:** DOC-ENG-RELATIONSHIP-MANAGER-AGENT · **جزء:** مدیر رابطه (Relationship Manager) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی مدیر رابطه است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** مدیر رابطه (Relationship Manager)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.relationship-manager`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-RELATIONSHIP-MANAGER-`
- **قرارداد:** `EngineContract`
- **گروه:** orm · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-RELATIONSHIP-MANAGER-01`, `DOC-ENG-RELATIONSHIP-MANAGER-02`, `DOC-ENG-RELATIONSHIP-MANAGER-03`, `DOC-ENG-RELATIONSHIP-MANAGER-04`, `DOC-ENG-RELATIONSHIP-MANAGER-05`, `DOC-ENG-RELATIONSHIP-MANAGER-06`, `DOC-ENG-RELATIONSHIP-MANAGER-07`, `DOC-ENG-RELATIONSHIP-MANAGER-08`, `DOC-ENG-RELATIONSHIP-MANAGER-09`, `DOC-ENG-RELATIONSHIP-MANAGER-10`, `DOC-ENG-RELATIONSHIP-MANAGER-11`, `DOC-ENG-RELATIONSHIP-MANAGER-12`, `DOC-ENG-RELATIONSHIP-MANAGER-13`, `DOC-ENG-RELATIONSHIP-MANAGER-14`, `DOC-ENG-RELATIONSHIP-MANAGER-15`, `DOC-ENG-RELATIONSHIP-MANAGER-16`, `DOC-ENG-RELATIONSHIP-MANAGER-17`، و `DOC-ENG-RELATIONSHIP-MANAGER-AGENT` (این فایل).

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.relationship-manager",
  "name": "Relationship Manager",
  "persian_name": "مدیر رابطه",
  "number": 109,
  "layer": 2,
  "phase": 310,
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

هنگام پیاده‌سازی یا ممیزی مدیر رابطه، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-RELATIONSHIP-MANAGER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
