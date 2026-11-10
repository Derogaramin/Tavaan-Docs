# Agent.md — حذف نرم (Soft Delete)

> **شناسه:** DOC-ENG-SOFT-DELETE-AGENT · **جزء:** حذف نرم (Soft Delete) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی حذف نرم است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** حذف نرم (Soft Delete)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.soft-delete`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-SOFT-DELETE-`
- **قرارداد:** `EngineContract`
- **گروه:** orm · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-SOFT-DELETE-01`, `DOC-ENG-SOFT-DELETE-02`, `DOC-ENG-SOFT-DELETE-03`, `DOC-ENG-SOFT-DELETE-04`, `DOC-ENG-SOFT-DELETE-05`, `DOC-ENG-SOFT-DELETE-06`, `DOC-ENG-SOFT-DELETE-07`, `DOC-ENG-SOFT-DELETE-08`, `DOC-ENG-SOFT-DELETE-09`, `DOC-ENG-SOFT-DELETE-10`, `DOC-ENG-SOFT-DELETE-11`, `DOC-ENG-SOFT-DELETE-12`, `DOC-ENG-SOFT-DELETE-13`, `DOC-ENG-SOFT-DELETE-14`, `DOC-ENG-SOFT-DELETE-15`, `DOC-ENG-SOFT-DELETE-16`, `DOC-ENG-SOFT-DELETE-17`، و `DOC-ENG-SOFT-DELETE-AGENT` (این فایل).

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.soft-delete",
  "name": "Soft Delete",
  "persian_name": "حذف نرم",
  "number": 111,
  "layer": 2,
  "phase": 330,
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

هنگام پیاده‌سازی یا ممیزی حذف نرم، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-SOFT-DELETE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
