# Agent.md — توزیع‌کنندهٔ رویداد (Event Dispatcher)

> **شناسه:** DOC-ENG-EVENT-DISPATCHER-AGENT · **جزء:** توزیع‌کنندهٔ رویداد (Event Dispatcher) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی توزیع‌کنندهٔ رویداد است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** توزیع‌کنندهٔ رویداد (Event Dispatcher)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.event-dispatcher`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-EVENT-DISPATCHER-`
- **قرارداد:** `EngineContract`
- **گروه:** event · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-EVENT-DISPATCHER-01`, `DOC-ENG-EVENT-DISPATCHER-02`, `DOC-ENG-EVENT-DISPATCHER-03`, `DOC-ENG-EVENT-DISPATCHER-04`, `DOC-ENG-EVENT-DISPATCHER-05`, `DOC-ENG-EVENT-DISPATCHER-06`, `DOC-ENG-EVENT-DISPATCHER-07`, `DOC-ENG-EVENT-DISPATCHER-08`, `DOC-ENG-EVENT-DISPATCHER-09`, `DOC-ENG-EVENT-DISPATCHER-10`, `DOC-ENG-EVENT-DISPATCHER-11`, `DOC-ENG-EVENT-DISPATCHER-12`, `DOC-ENG-EVENT-DISPATCHER-13`, `DOC-ENG-EVENT-DISPATCHER-14`, `DOC-ENG-EVENT-DISPATCHER-15`, `DOC-ENG-EVENT-DISPATCHER-16`, `DOC-ENG-EVENT-DISPATCHER-17`، و `DOC-ENG-EVENT-DISPATCHER-AGENT` (این فایل).

## وابستگی‌ها

موتور 71 — Event Bus (اتوبوس رویداد)

## استثناهای اختصاصی

EventException (Publish/Subscribe/Schema/Dispatch).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.event-dispatcher",
  "name": "Event Dispatcher",
  "persian_name": "توزیع‌کنندهٔ رویداد",
  "number": 72,
  "layer": 2,
  "phase": 710,
  "group": "event",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.event-bus"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی توزیع‌کنندهٔ رویداد، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-EVENT-DISPATCHER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
