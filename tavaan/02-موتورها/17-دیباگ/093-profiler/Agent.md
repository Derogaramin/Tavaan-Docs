# Agent.md — پروفایلر (Profiler)

> **شناسه:** DOC-ENG-PROFILER-AGENT · **جزء:** پروفایلر (Profiler) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی پروفایلر است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** پروفایلر (Profiler)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.profiler`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-PROFILER-`
- **قرارداد:** `EngineContract`
- **گروه:** debug · **لایه:** 2 · **پروفایل:** ['dev']

## شناسه‌های جنبه‌ای

`DOC-ENG-PROFILER-01`, `DOC-ENG-PROFILER-02`, `DOC-ENG-PROFILER-03`, `DOC-ENG-PROFILER-04`, `DOC-ENG-PROFILER-05`, `DOC-ENG-PROFILER-06`, `DOC-ENG-PROFILER-07`, `DOC-ENG-PROFILER-08`, `DOC-ENG-PROFILER-09`, `DOC-ENG-PROFILER-10`, `DOC-ENG-PROFILER-11`, `DOC-ENG-PROFILER-12`, `DOC-ENG-PROFILER-13`, `DOC-ENG-PROFILER-14`, `DOC-ENG-PROFILER-15`, `DOC-ENG-PROFILER-16`, `DOC-ENG-PROFILER-17`، و `DOC-ENG-PROFILER-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

DebugException (Dump/Profile/Emit).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.profiler",
  "name": "Profiler",
  "persian_name": "پروفایلر",
  "number": 93,
  "layer": 2,
  "phase": 1080,
  "group": "debug",
  "profile": [
    "dev"
  ],
  "survival": "non-vital",
  "depends_on": [],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی پروفایلر، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-PROFILER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
