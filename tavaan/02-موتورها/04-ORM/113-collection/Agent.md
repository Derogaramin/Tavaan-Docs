# Agent.md — مجموعه (Collection)

> **شناسه:** DOC-ENG-COLLECTION-AGENT · **جزء:** مجموعه (Collection) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی مجموعه است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** مجموعه (Collection)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.collection`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-COLLECTION-`
- **قرارداد:** `EngineContract`
- **گروه:** orm · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-COLLECTION-01`, `DOC-ENG-COLLECTION-02`, `DOC-ENG-COLLECTION-03`, `DOC-ENG-COLLECTION-04`, `DOC-ENG-COLLECTION-05`, `DOC-ENG-COLLECTION-06`, `DOC-ENG-COLLECTION-07`, `DOC-ENG-COLLECTION-08`, `DOC-ENG-COLLECTION-09`, `DOC-ENG-COLLECTION-10`, `DOC-ENG-COLLECTION-11`, `DOC-ENG-COLLECTION-12`, `DOC-ENG-COLLECTION-13`, `DOC-ENG-COLLECTION-14`, `DOC-ENG-COLLECTION-15`, `DOC-ENG-COLLECTION-16`, `DOC-ENG-COLLECTION-17`، و `DOC-ENG-COLLECTION-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.collection",
  "name": "Collection",
  "persian_name": "مجموعه",
  "number": 113,
  "layer": 0,
  "phase": 350,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی مجموعه، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-COLLECTION-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
