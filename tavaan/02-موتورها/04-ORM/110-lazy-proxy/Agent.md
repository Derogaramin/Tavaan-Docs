# Agent.md — پراکسی تنبل (Lazy Proxy)

> **شناسه:** DOC-ENG-LAZY-PROXY-AGENT · **جزء:** پراکسی تنبل (Lazy Proxy) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی پراکسی تنبل است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** پراکسی تنبل (Lazy Proxy)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.lazy-proxy`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-LAZY-PROXY-`
- **قرارداد:** `EngineContract`
- **گروه:** orm · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-LAZY-PROXY-01`, `DOC-ENG-LAZY-PROXY-02`, `DOC-ENG-LAZY-PROXY-03`, `DOC-ENG-LAZY-PROXY-04`, `DOC-ENG-LAZY-PROXY-05`, `DOC-ENG-LAZY-PROXY-06`, `DOC-ENG-LAZY-PROXY-07`, `DOC-ENG-LAZY-PROXY-08`, `DOC-ENG-LAZY-PROXY-09`, `DOC-ENG-LAZY-PROXY-10`, `DOC-ENG-LAZY-PROXY-11`, `DOC-ENG-LAZY-PROXY-12`, `DOC-ENG-LAZY-PROXY-13`, `DOC-ENG-LAZY-PROXY-14`, `DOC-ENG-LAZY-PROXY-15`, `DOC-ENG-LAZY-PROXY-16`, `DOC-ENG-LAZY-PROXY-17`، و `DOC-ENG-LAZY-PROXY-AGENT` (این فایل).

## وابستگی‌ها

موتور 109 — Relationship Manager (مدیر رابطه)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.lazy-proxy",
  "name": "Lazy Proxy",
  "persian_name": "پراکسی تنبل",
  "number": 110,
  "layer": 2,
  "phase": 320,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.relationship-manager"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی پراکسی تنبل، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-LAZY-PROXY-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
