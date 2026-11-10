# Agent.md — شیء انتقال داده (DTO)

> **شناسه:** DOC-ENG-DTO-AGENT · **جزء:** شیء انتقال داده (DTO) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی شیء انتقال داده است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** شیء انتقال داده (DTO)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.dto`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-DTO-`
- **قرارداد:** `EngineContract`
- **گروه:** orm · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-DTO-01`, `DOC-ENG-DTO-02`, `DOC-ENG-DTO-03`, `DOC-ENG-DTO-04`, `DOC-ENG-DTO-05`, `DOC-ENG-DTO-06`, `DOC-ENG-DTO-07`, `DOC-ENG-DTO-08`, `DOC-ENG-DTO-09`, `DOC-ENG-DTO-10`, `DOC-ENG-DTO-11`, `DOC-ENG-DTO-12`, `DOC-ENG-DTO-13`, `DOC-ENG-DTO-14`, `DOC-ENG-DTO-15`, `DOC-ENG-DTO-16`, `DOC-ENG-DTO-17`، و `DOC-ENG-DTO-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.dto",
  "name": "DTO",
  "persian_name": "شیء انتقال داده",
  "number": 115,
  "layer": 0,
  "phase": 370,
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

هنگام پیاده‌سازی یا ممیزی شیء انتقال داده، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-DTO-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
