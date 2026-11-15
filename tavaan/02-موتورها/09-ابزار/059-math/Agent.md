# Agent.md — ریاضی (Math)

> **شناسه:** DOC-ENG-MATH-AGENT · **جزء:** ریاضی (Math) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی ریاضی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** ریاضی (Math)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.math`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-MATH-`
- **قرارداد:** `EngineContract`
- **گروه:** utility · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-MATH-01`, `DOC-ENG-MATH-02`, `DOC-ENG-MATH-03`, `DOC-ENG-MATH-04`, `DOC-ENG-MATH-05`, `DOC-ENG-MATH-06`, `DOC-ENG-MATH-07`, `DOC-ENG-MATH-08`, `DOC-ENG-MATH-09`, `DOC-ENG-MATH-10`, `DOC-ENG-MATH-11`, `DOC-ENG-MATH-12`, `DOC-ENG-MATH-13`, `DOC-ENG-MATH-14`, `DOC-ENG-MATH-15`, `DOC-ENG-MATH-16`, `DOC-ENG-MATH-17`، و `DOC-ENG-MATH-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.math",
  "name": "Math",
  "persian_name": "ریاضی",
  "number": 59,
  "layer": 0,
  "phase": 199,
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

هنگام پیاده‌سازی یا ممیزی ریاضی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-MATH-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
