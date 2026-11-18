# Agent.md — خط فرمان (CLI)

> **شناسه:** DOC-ENG-CLI-AGENT · **جزء:** خط فرمان (CLI) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی خط فرمان است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** خط فرمان (CLI)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.cli`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-CLI-`
- **قرارداد:** `EngineContract`
- **گروه:** server · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-CLI-01`, `DOC-ENG-CLI-02`, `DOC-ENG-CLI-03`, `DOC-ENG-CLI-04`, `DOC-ENG-CLI-05`, `DOC-ENG-CLI-06`, `DOC-ENG-CLI-07`, `DOC-ENG-CLI-08`, `DOC-ENG-CLI-09`, `DOC-ENG-CLI-10`, `DOC-ENG-CLI-11`, `DOC-ENG-CLI-12`, `DOC-ENG-CLI-13`, `DOC-ENG-CLI-14`, `DOC-ENG-CLI-15`, `DOC-ENG-CLI-16`, `DOC-ENG-CLI-17`، و `DOC-ENG-CLI-AGENT` (این فایل).

## وابستگی‌ها

موتور 5 — Container (کانتینر)

## استثناهای اختصاصی

ServerException (Port/Preload/CLI)؛ CliException (CommandNotFound/Execution/Argument).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.cli",
  "name": "CLI",
  "persian_name": "خط فرمان",
  "number": 76,
  "layer": 2,
  "phase": 750,
  "group": "server",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.container"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی خط فرمان، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-CLI-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
