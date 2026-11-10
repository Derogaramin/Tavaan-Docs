# Agent.md — زمان‌سنج (Timestampable)

> **شناسه:** DOC-ENG-TIMESTAMPABLE-AGENT · **جزء:** زمان‌سنج (Timestampable) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی زمان‌سنج است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** زمان‌سنج (Timestampable)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.timestampable`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-TIMESTAMPABLE-`
- **قرارداد:** `EngineContract`
- **گروه:** orm · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-TIMESTAMPABLE-01`, `DOC-ENG-TIMESTAMPABLE-02`, `DOC-ENG-TIMESTAMPABLE-03`, `DOC-ENG-TIMESTAMPABLE-04`, `DOC-ENG-TIMESTAMPABLE-05`, `DOC-ENG-TIMESTAMPABLE-06`, `DOC-ENG-TIMESTAMPABLE-07`, `DOC-ENG-TIMESTAMPABLE-08`, `DOC-ENG-TIMESTAMPABLE-09`, `DOC-ENG-TIMESTAMPABLE-10`, `DOC-ENG-TIMESTAMPABLE-11`, `DOC-ENG-TIMESTAMPABLE-12`, `DOC-ENG-TIMESTAMPABLE-13`, `DOC-ENG-TIMESTAMPABLE-14`, `DOC-ENG-TIMESTAMPABLE-15`, `DOC-ENG-TIMESTAMPABLE-16`, `DOC-ENG-TIMESTAMPABLE-17`، و `DOC-ENG-TIMESTAMPABLE-AGENT` (این فایل).

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.timestampable",
  "name": "Timestampable",
  "persian_name": "زمان‌سنج",
  "number": 112,
  "layer": 2,
  "phase": 340,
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

هنگام پیاده‌سازی یا ممیزی زمان‌سنج، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-TIMESTAMPABLE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
