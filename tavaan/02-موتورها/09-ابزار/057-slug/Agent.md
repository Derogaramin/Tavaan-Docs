# Agent.md — اسلاگ (Slug)

> **شناسه:** DOC-ENG-SLUG-AGENT · **جزء:** اسلاگ (Slug) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی اسلاگ است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** اسلاگ (Slug)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.slug`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-SLUG-`
- **قرارداد:** `EngineContract`
- **گروه:** utility · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-SLUG-01`, `DOC-ENG-SLUG-02`, `DOC-ENG-SLUG-03`, `DOC-ENG-SLUG-04`, `DOC-ENG-SLUG-05`, `DOC-ENG-SLUG-06`, `DOC-ENG-SLUG-07`, `DOC-ENG-SLUG-08`, `DOC-ENG-SLUG-09`, `DOC-ENG-SLUG-10`, `DOC-ENG-SLUG-11`, `DOC-ENG-SLUG-12`, `DOC-ENG-SLUG-13`, `DOC-ENG-SLUG-14`, `DOC-ENG-SLUG-15`, `DOC-ENG-SLUG-16`, `DOC-ENG-SLUG-17`، و `DOC-ENG-SLUG-AGENT` (این فایل).

## وابستگی‌ها

موتور 52 — String (رشته)

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.slug",
  "name": "Slug",
  "persian_name": "اسلاگ",
  "number": 57,
  "layer": 1,
  "phase": 195,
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

هنگام پیاده‌سازی یا ممیزی اسلاگ، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-SLUG-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
