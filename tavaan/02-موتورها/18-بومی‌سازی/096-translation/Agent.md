# Agent.md — ترجمه (Translation)

> **شناسه:** DOC-ENG-TRANSLATION-AGENT · **جزء:** ترجمه (Translation) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی ترجمه است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** ترجمه (Translation)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.translation`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-TRANSLATION-`
- **قرارداد:** `EngineContract`
- **گروه:** localization · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-TRANSLATION-01`, `DOC-ENG-TRANSLATION-02`, `DOC-ENG-TRANSLATION-03`, `DOC-ENG-TRANSLATION-04`, `DOC-ENG-TRANSLATION-05`, `DOC-ENG-TRANSLATION-06`, `DOC-ENG-TRANSLATION-07`, `DOC-ENG-TRANSLATION-08`, `DOC-ENG-TRANSLATION-09`, `DOC-ENG-TRANSLATION-10`, `DOC-ENG-TRANSLATION-11`, `DOC-ENG-TRANSLATION-12`, `DOC-ENG-TRANSLATION-13`, `DOC-ENG-TRANSLATION-14`, `DOC-ENG-TRANSLATION-15`, `DOC-ENG-TRANSLATION-16`, `DOC-ENG-TRANSLATION-17`، و `DOC-ENG-TRANSLATION-AGENT` (این فایل).

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

LocalizationException (Locale/Translation/MissingKey).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.translation",
  "name": "Translation",
  "persian_name": "ترجمه",
  "number": 96,
  "layer": 1,
  "phase": 1110,
  "group": "localization",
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

هنگام پیاده‌سازی یا ممیزی ترجمه، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-TRANSLATION-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
