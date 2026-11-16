# Agent.md — درایور کش فایل (File Cache Driver)

> **شناسه:** DOC-ENG-FILE-CACHE-DRIVER-AGENT · **جزء:** درایور کش فایل (File Cache Driver) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی درایور کش فایل است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** درایور کش فایل (File Cache Driver)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.file-cache-driver`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-FILE-CACHE-DRIVER-`
- **قرارداد:** `EngineContract`
- **گروه:** cache · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-FILE-CACHE-DRIVER-01`, `DOC-ENG-FILE-CACHE-DRIVER-02`, `DOC-ENG-FILE-CACHE-DRIVER-03`, `DOC-ENG-FILE-CACHE-DRIVER-04`, `DOC-ENG-FILE-CACHE-DRIVER-05`, `DOC-ENG-FILE-CACHE-DRIVER-06`, `DOC-ENG-FILE-CACHE-DRIVER-07`, `DOC-ENG-FILE-CACHE-DRIVER-08`, `DOC-ENG-FILE-CACHE-DRIVER-09`, `DOC-ENG-FILE-CACHE-DRIVER-10`, `DOC-ENG-FILE-CACHE-DRIVER-11`, `DOC-ENG-FILE-CACHE-DRIVER-12`, `DOC-ENG-FILE-CACHE-DRIVER-13`, `DOC-ENG-FILE-CACHE-DRIVER-14`, `DOC-ENG-FILE-CACHE-DRIVER-15`, `DOC-ENG-FILE-CACHE-DRIVER-16`, `DOC-ENG-FILE-CACHE-DRIVER-17`، و `DOC-ENG-FILE-CACHE-DRIVER-AGENT` (این فایل).

## وابستگی‌ها

موتور 62 — Cache (کش)، موتور 6 — File (فایل)

## استثناهای اختصاصی

CacheException (Driver/Invalidation/Serialization).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.file-cache-driver",
  "name": "File Cache Driver",
  "persian_name": "درایور کش فایل",
  "number": 63,
  "layer": 1,
  "phase": 610,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.cache",
    "engine.file"
  ],
  "swappable": true
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی درایور کش فایل، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-FILE-CACHE-DRIVER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
