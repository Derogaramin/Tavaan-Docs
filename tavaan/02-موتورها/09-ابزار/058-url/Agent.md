# Agent.md — URL (URL)

> **شناسه:** DOC-ENG-URL-AGENT · **جزء:** URL (URL) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی URL است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** URL (URL)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.url`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-URL-`
- **قرارداد:** `EngineContract`
- **گروه:** utility · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-URL-01`, `DOC-ENG-URL-02`, `DOC-ENG-URL-03`, `DOC-ENG-URL-04`, `DOC-ENG-URL-05`, `DOC-ENG-URL-06`, `DOC-ENG-URL-07`, `DOC-ENG-URL-08`, `DOC-ENG-URL-09`, `DOC-ENG-URL-10`, `DOC-ENG-URL-11`, `DOC-ENG-URL-12`, `DOC-ENG-URL-13`, `DOC-ENG-URL-14`, `DOC-ENG-URL-15`, `DOC-ENG-URL-16`, `DOC-ENG-URL-17`، و `DOC-ENG-URL-AGENT` (این فایل).

## وابستگی‌ها

موتور 52 — String (رشته)

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.url",
  "name": "URL",
  "persian_name": "URL",
  "number": 58,
  "layer": 1,
  "phase": 198,
  "group": "utility",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.string"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی URL، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-URL-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
