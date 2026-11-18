# Agent.md — پیش‌بارگذاری (Preload)

> **شناسه:** DOC-ENG-PRELOAD-AGENT · **جزء:** پیش‌بارگذاری (Preload) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی پیش‌بارگذاری است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** پیش‌بارگذاری (Preload)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.preload`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-PRELOAD-`
- **قرارداد:** `EngineContract`
- **گروه:** server · **لایه:** 2 · **پروفایل:** ['full']

## شناسه‌های جنبه‌ای

`DOC-ENG-PRELOAD-01`, `DOC-ENG-PRELOAD-02`, `DOC-ENG-PRELOAD-03`, `DOC-ENG-PRELOAD-04`, `DOC-ENG-PRELOAD-05`, `DOC-ENG-PRELOAD-06`, `DOC-ENG-PRELOAD-07`, `DOC-ENG-PRELOAD-08`, `DOC-ENG-PRELOAD-09`, `DOC-ENG-PRELOAD-10`, `DOC-ENG-PRELOAD-11`, `DOC-ENG-PRELOAD-12`, `DOC-ENG-PRELOAD-13`, `DOC-ENG-PRELOAD-14`, `DOC-ENG-PRELOAD-15`, `DOC-ENG-PRELOAD-16`, `DOC-ENG-PRELOAD-17`، و `DOC-ENG-PRELOAD-AGENT` (این فایل).

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

ServerException (Port/Preload/CLI)؛ CliException (CommandNotFound/Execution/Argument).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.preload",
  "name": "Preload",
  "persian_name": "پیش‌بارگذاری",
  "number": 75,
  "layer": 2,
  "phase": 740,
  "group": "server",
  "profile": [
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.file"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی پیش‌بارگذاری، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-PRELOAD-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
