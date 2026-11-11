# Agent.md — کارخانهٔ Entity (Entity Factory)

> **شناسه:** DOC-ENG-ENTITY-FACTORY-AGENT · **جزء:** کارخانهٔ Entity (Entity Factory) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی کارخانهٔ Entity است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** کارخانهٔ Entity (Entity Factory)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.entity-factory`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-ENTITY-FACTORY-`
- **قرارداد:** `EngineContract`
- **گروه:** orm · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-ENTITY-FACTORY-01`, `DOC-ENG-ENTITY-FACTORY-02`, `DOC-ENG-ENTITY-FACTORY-03`, `DOC-ENG-ENTITY-FACTORY-04`, `DOC-ENG-ENTITY-FACTORY-05`, `DOC-ENG-ENTITY-FACTORY-06`, `DOC-ENG-ENTITY-FACTORY-07`, `DOC-ENG-ENTITY-FACTORY-08`, `DOC-ENG-ENTITY-FACTORY-09`, `DOC-ENG-ENTITY-FACTORY-10`, `DOC-ENG-ENTITY-FACTORY-11`, `DOC-ENG-ENTITY-FACTORY-12`, `DOC-ENG-ENTITY-FACTORY-13`, `DOC-ENG-ENTITY-FACTORY-14`, `DOC-ENG-ENTITY-FACTORY-15`, `DOC-ENG-ENTITY-FACTORY-16`, `DOC-ENG-ENTITY-FACTORY-17`، و `DOC-ENG-ENTITY-FACTORY-AGENT` (این فایل).

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.entity-factory",
  "name": "Entity Factory",
  "persian_name": "کارخانهٔ Entity",
  "number": 116,
  "layer": 1,
  "phase": 380,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.orm-core"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی کارخانهٔ Entity، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-ENTITY-FACTORY-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
