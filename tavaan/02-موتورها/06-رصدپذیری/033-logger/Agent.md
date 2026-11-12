# Agent.md — ثبت‌گر (Logger)

> **شناسه:** DOC-ENG-LOGGER-AGENT · **جزء:** ثبت‌گر (Logger) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی ثبت‌گر است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** ثبت‌گر (Logger)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.logger`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-LOGGER-`
- **قرارداد:** `EngineContract`
- **گروه:** observability · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-LOGGER-01`, `DOC-ENG-LOGGER-02`, `DOC-ENG-LOGGER-03`, `DOC-ENG-LOGGER-04`, `DOC-ENG-LOGGER-05`, `DOC-ENG-LOGGER-06`, `DOC-ENG-LOGGER-07`, `DOC-ENG-LOGGER-08`, `DOC-ENG-LOGGER-09`, `DOC-ENG-LOGGER-10`, `DOC-ENG-LOGGER-11`, `DOC-ENG-LOGGER-12`, `DOC-ENG-LOGGER-13`, `DOC-ENG-LOGGER-14`, `DOC-ENG-LOGGER-15`, `DOC-ENG-LOGGER-16`, `DOC-ENG-LOGGER-17`، و `DOC-ENG-LOGGER-AGENT` (این فایل).

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

InfrastructureException (Logger/Cache/Queue) زمانی که خود زیرساخت شکست می‌خورد.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.logger",
  "name": "Logger",
  "persian_name": "ثبت‌گر",
  "number": 33,
  "layer": 1,
  "phase": 450,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی ثبت‌گر، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-LOGGER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
