# Agent.md — کش (Cache)

> **شناسه:** DOC-ENG-CACHE-AGENT · **جزء:** کش (Cache) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی کش است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** کش (Cache)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.cache`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-CACHE-`
- **قرارداد:** `EngineContract`
- **گروه:** cache · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-CACHE-01`, `DOC-ENG-CACHE-02`, `DOC-ENG-CACHE-03`, `DOC-ENG-CACHE-04`, `DOC-ENG-CACHE-05`, `DOC-ENG-CACHE-06`, `DOC-ENG-CACHE-07`, `DOC-ENG-CACHE-08`, `DOC-ENG-CACHE-09`, `DOC-ENG-CACHE-10`, `DOC-ENG-CACHE-11`, `DOC-ENG-CACHE-12`, `DOC-ENG-CACHE-13`, `DOC-ENG-CACHE-14`, `DOC-ENG-CACHE-15`, `DOC-ENG-CACHE-16`, `DOC-ENG-CACHE-17`، و `DOC-ENG-CACHE-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

CacheException (Driver/Invalidation/Serialization).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.cache",
  "name": "Cache",
  "persian_name": "کش",
  "number": 62,
  "layer": 1,
  "phase": 600,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": true
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی کش، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-CACHE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
