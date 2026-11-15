# Agent.md — رشته (String)

> **شناسه:** DOC-ENG-STRING-AGENT · **جزء:** رشته (String) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی رشته است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** رشته (String)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.string`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-STRING-`
- **قرارداد:** `EngineContract`
- **گروه:** utility · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-STRING-01`, `DOC-ENG-STRING-02`, `DOC-ENG-STRING-03`, `DOC-ENG-STRING-04`, `DOC-ENG-STRING-05`, `DOC-ENG-STRING-06`, `DOC-ENG-STRING-07`, `DOC-ENG-STRING-08`, `DOC-ENG-STRING-09`, `DOC-ENG-STRING-10`, `DOC-ENG-STRING-11`, `DOC-ENG-STRING-12`, `DOC-ENG-STRING-13`, `DOC-ENG-STRING-14`, `DOC-ENG-STRING-15`, `DOC-ENG-STRING-16`, `DOC-ENG-STRING-17`، و `DOC-ENG-STRING-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.string",
  "name": "String",
  "persian_name": "رشته",
  "number": 52,
  "layer": 0,
  "phase": 150,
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

هنگام پیاده‌سازی یا ممیزی رشته، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-STRING-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
