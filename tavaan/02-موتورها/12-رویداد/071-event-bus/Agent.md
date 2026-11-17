# Agent.md — اتوبوس رویداد (Event Bus)

> **شناسه:** DOC-ENG-EVENT-BUS-AGENT · **جزء:** اتوبوس رویداد (Event Bus) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی اتوبوس رویداد است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** اتوبوس رویداد (Event Bus)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.event-bus`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-EVENT-BUS-`
- **قرارداد:** `EngineContract`
- **گروه:** event · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-EVENT-BUS-01`, `DOC-ENG-EVENT-BUS-02`, `DOC-ENG-EVENT-BUS-03`, `DOC-ENG-EVENT-BUS-04`, `DOC-ENG-EVENT-BUS-05`, `DOC-ENG-EVENT-BUS-06`, `DOC-ENG-EVENT-BUS-07`, `DOC-ENG-EVENT-BUS-08`, `DOC-ENG-EVENT-BUS-09`, `DOC-ENG-EVENT-BUS-10`, `DOC-ENG-EVENT-BUS-11`, `DOC-ENG-EVENT-BUS-12`, `DOC-ENG-EVENT-BUS-13`, `DOC-ENG-EVENT-BUS-14`, `DOC-ENG-EVENT-BUS-15`, `DOC-ENG-EVENT-BUS-16`, `DOC-ENG-EVENT-BUS-17`، و `DOC-ENG-EVENT-BUS-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

EventException (Publish/Subscribe/Schema/Dispatch).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.event-bus",
  "name": "Event Bus",
  "persian_name": "اتوبوس رویداد",
  "number": 71,
  "layer": 2,
  "phase": 700,
  "group": "event",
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

هنگام پیاده‌سازی یا ممیزی اتوبوس رویداد، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-EVENT-BUS-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
