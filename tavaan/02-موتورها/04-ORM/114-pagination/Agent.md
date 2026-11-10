# Agent.md — صفحه‌بندی (Pagination)

> **شناسه:** DOC-ENG-PAGINATION-AGENT · **جزء:** صفحه‌بندی (Pagination) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی صفحه‌بندی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** صفحه‌بندی (Pagination)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.pagination`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-PAGINATION-`
- **قرارداد:** `EngineContract`
- **گروه:** orm · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-PAGINATION-01`, `DOC-ENG-PAGINATION-02`, `DOC-ENG-PAGINATION-03`, `DOC-ENG-PAGINATION-04`, `DOC-ENG-PAGINATION-05`, `DOC-ENG-PAGINATION-06`, `DOC-ENG-PAGINATION-07`, `DOC-ENG-PAGINATION-08`, `DOC-ENG-PAGINATION-09`, `DOC-ENG-PAGINATION-10`, `DOC-ENG-PAGINATION-11`, `DOC-ENG-PAGINATION-12`, `DOC-ENG-PAGINATION-13`, `DOC-ENG-PAGINATION-14`, `DOC-ENG-PAGINATION-15`, `DOC-ENG-PAGINATION-16`, `DOC-ENG-PAGINATION-17`، و `DOC-ENG-PAGINATION-AGENT` (این فایل).

## وابستگی‌ها

موتور 15 — Query Builder (سازندهٔ کوئری)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.pagination",
  "name": "Pagination",
  "persian_name": "صفحه‌بندی",
  "number": 114,
  "layer": 2,
  "phase": 360,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.query-builder"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی صفحه‌بندی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-PAGINATION-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
