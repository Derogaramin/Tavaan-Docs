# Agent.md — درایور کش Redis (Redis Cache Driver)

> **شناسه:** DOC-ENG-REDIS-CACHE-DRIVER-AGENT · **جزء:** درایور کش Redis (Redis Cache Driver) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی درایور کش Redis است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** درایور کش Redis (Redis Cache Driver)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.redis-cache-driver`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-REDIS-CACHE-DRIVER-`
- **قرارداد:** `EngineContract`
- **گروه:** cache · **لایه:** 2 · **پروفایل:** ['full']

## شناسه‌های جنبه‌ای

`DOC-ENG-REDIS-CACHE-DRIVER-01`, `DOC-ENG-REDIS-CACHE-DRIVER-02`, `DOC-ENG-REDIS-CACHE-DRIVER-03`, `DOC-ENG-REDIS-CACHE-DRIVER-04`, `DOC-ENG-REDIS-CACHE-DRIVER-05`, `DOC-ENG-REDIS-CACHE-DRIVER-06`, `DOC-ENG-REDIS-CACHE-DRIVER-07`, `DOC-ENG-REDIS-CACHE-DRIVER-08`, `DOC-ENG-REDIS-CACHE-DRIVER-09`, `DOC-ENG-REDIS-CACHE-DRIVER-10`, `DOC-ENG-REDIS-CACHE-DRIVER-11`, `DOC-ENG-REDIS-CACHE-DRIVER-12`, `DOC-ENG-REDIS-CACHE-DRIVER-13`, `DOC-ENG-REDIS-CACHE-DRIVER-14`, `DOC-ENG-REDIS-CACHE-DRIVER-15`, `DOC-ENG-REDIS-CACHE-DRIVER-16`, `DOC-ENG-REDIS-CACHE-DRIVER-17`، و `DOC-ENG-REDIS-CACHE-DRIVER-AGENT` (این فایل).

## وابستگی‌ها

موتور 62 — Cache (کش)

## استثناهای اختصاصی

CacheException (Driver/Invalidation/Serialization).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.redis-cache-driver",
  "name": "Redis Cache Driver",
  "persian_name": "درایور کش Redis",
  "number": 65,
  "layer": 2,
  "phase": 630,
  "group": "cache",
  "profile": [
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.cache"
  ],
  "swappable": true
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی درایور کش Redis، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-REDIS-CACHE-DRIVER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
