# Agent.md — آرایه (Array)

> **شناسه:** DOC-ENG-ARRAY-AGENT · **جزء:** آرایه (Array) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی آرایه است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** آرایه (Array)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.array`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-ARRAY-`
- **قرارداد:** `EngineContract`
- **گروه:** utility · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-ARRAY-01`, `DOC-ENG-ARRAY-02`, `DOC-ENG-ARRAY-03`, `DOC-ENG-ARRAY-04`, `DOC-ENG-ARRAY-05`, `DOC-ENG-ARRAY-06`, `DOC-ENG-ARRAY-07`, `DOC-ENG-ARRAY-08`, `DOC-ENG-ARRAY-09`, `DOC-ENG-ARRAY-10`, `DOC-ENG-ARRAY-11`, `DOC-ENG-ARRAY-12`, `DOC-ENG-ARRAY-13`, `DOC-ENG-ARRAY-14`, `DOC-ENG-ARRAY-15`, `DOC-ENG-ARRAY-16`, `DOC-ENG-ARRAY-17`، و `DOC-ENG-ARRAY-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.array",
  "name": "Array",
  "persian_name": "آرایه",
  "number": 53,
  "layer": 0,
  "phase": 160,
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

هنگام پیاده‌سازی یا ممیزی آرایه، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-ARRAY-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
