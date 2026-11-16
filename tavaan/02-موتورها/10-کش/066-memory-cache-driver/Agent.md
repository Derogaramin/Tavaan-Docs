# Agent.md — درایور کش حافظه (Memory Cache Driver)

> **شناسه:** DOC-ENG-MEMORY-CACHE-DRIVER-AGENT · **جزء:** درایور کش حافظه (Memory Cache Driver) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی درایور کش حافظه است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** درایور کش حافظه (Memory Cache Driver)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.memory-cache-driver`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-MEMORY-CACHE-DRIVER-`
- **قرارداد:** `EngineContract`
- **گروه:** cache · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-MEMORY-CACHE-DRIVER-01`, `DOC-ENG-MEMORY-CACHE-DRIVER-02`, `DOC-ENG-MEMORY-CACHE-DRIVER-03`, `DOC-ENG-MEMORY-CACHE-DRIVER-04`, `DOC-ENG-MEMORY-CACHE-DRIVER-05`, `DOC-ENG-MEMORY-CACHE-DRIVER-06`, `DOC-ENG-MEMORY-CACHE-DRIVER-07`, `DOC-ENG-MEMORY-CACHE-DRIVER-08`, `DOC-ENG-MEMORY-CACHE-DRIVER-09`, `DOC-ENG-MEMORY-CACHE-DRIVER-10`, `DOC-ENG-MEMORY-CACHE-DRIVER-11`, `DOC-ENG-MEMORY-CACHE-DRIVER-12`, `DOC-ENG-MEMORY-CACHE-DRIVER-13`, `DOC-ENG-MEMORY-CACHE-DRIVER-14`, `DOC-ENG-MEMORY-CACHE-DRIVER-15`, `DOC-ENG-MEMORY-CACHE-DRIVER-16`, `DOC-ENG-MEMORY-CACHE-DRIVER-17`، و `DOC-ENG-MEMORY-CACHE-DRIVER-AGENT` (این فایل).

## وابستگی‌ها

موتور 62 — Cache (کش)

## استثناهای اختصاصی

CacheException (Driver/Invalidation/Serialization).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.memory-cache-driver",
  "name": "Memory Cache Driver",
  "persian_name": "درایور کش حافظه",
  "number": 66,
  "layer": 1,
  "phase": 640,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.cache"
  ],
  "swappable": true
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی درایور کش حافظه، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-MEMORY-CACHE-DRIVER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
