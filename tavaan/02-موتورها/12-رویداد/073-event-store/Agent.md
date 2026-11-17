# Agent.md — ذخیرهٔ رویداد (Event Store)

> **شناسه:** DOC-ENG-EVENT-STORE-AGENT · **جزء:** ذخیرهٔ رویداد (Event Store) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی ذخیرهٔ رویداد است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** ذخیرهٔ رویداد (Event Store)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.event-store`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-EVENT-STORE-`
- **قرارداد:** `EngineContract`
- **گروه:** event · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-EVENT-STORE-01`, `DOC-ENG-EVENT-STORE-02`, `DOC-ENG-EVENT-STORE-03`, `DOC-ENG-EVENT-STORE-04`, `DOC-ENG-EVENT-STORE-05`, `DOC-ENG-EVENT-STORE-06`, `DOC-ENG-EVENT-STORE-07`, `DOC-ENG-EVENT-STORE-08`, `DOC-ENG-EVENT-STORE-09`, `DOC-ENG-EVENT-STORE-10`, `DOC-ENG-EVENT-STORE-11`, `DOC-ENG-EVENT-STORE-12`, `DOC-ENG-EVENT-STORE-13`, `DOC-ENG-EVENT-STORE-14`, `DOC-ENG-EVENT-STORE-15`, `DOC-ENG-EVENT-STORE-16`, `DOC-ENG-EVENT-STORE-17`، و `DOC-ENG-EVENT-STORE-AGENT` (این فایل).

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)، موتور 71 — Event Bus (اتوبوس رویداد)

## استثناهای اختصاصی

EventException (Publish/Subscribe/Schema/Dispatch).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.event-store",
  "name": "Event Store",
  "persian_name": "ذخیرهٔ رویداد",
  "number": 73,
  "layer": 2,
  "phase": 720,
  "group": "event",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.database",
    "engine.event-bus"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی ذخیرهٔ رویداد، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-EVENT-STORE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
