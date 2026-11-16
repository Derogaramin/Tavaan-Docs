# Agent.md — ساعت (Clock)

> **شناسه:** DOC-ENG-CLOCK-AGENT · **جزء:** ساعت (Clock) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی ساعت است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** ساعت (Clock)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.clock`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-CLOCK-`
- **قرارداد:** `EngineContract`
- **گروه:** utility · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-CLOCK-01`, `DOC-ENG-CLOCK-02`, `DOC-ENG-CLOCK-03`, `DOC-ENG-CLOCK-04`, `DOC-ENG-CLOCK-05`, `DOC-ENG-CLOCK-06`, `DOC-ENG-CLOCK-07`, `DOC-ENG-CLOCK-08`, `DOC-ENG-CLOCK-09`, `DOC-ENG-CLOCK-10`, `DOC-ENG-CLOCK-11`, `DOC-ENG-CLOCK-12`, `DOC-ENG-CLOCK-13`, `DOC-ENG-CLOCK-14`, `DOC-ENG-CLOCK-15`, `DOC-ENG-CLOCK-16`, `DOC-ENG-CLOCK-17`، و `DOC-ENG-CLOCK-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.clock",
  "name": "Clock",
  "persian_name": "ساعت",
  "number": 119,
  "layer": 0,
  "phase": 185,
  "group": "utility",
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

هنگام پیاده‌سازی یا ممیزی ساعت، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-CLOCK-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
