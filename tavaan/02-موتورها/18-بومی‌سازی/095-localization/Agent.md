# Agent.md — بومی‌سازی (Localization)

> **شناسه:** DOC-ENG-LOCALIZATION-AGENT · **جزء:** بومی‌سازی (Localization) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی بومی‌سازی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** بومی‌سازی (Localization)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.localization`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-LOCALIZATION-`
- **قرارداد:** `EngineContract`
- **گروه:** localization · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-LOCALIZATION-01`, `DOC-ENG-LOCALIZATION-02`, `DOC-ENG-LOCALIZATION-03`, `DOC-ENG-LOCALIZATION-04`, `DOC-ENG-LOCALIZATION-05`, `DOC-ENG-LOCALIZATION-06`, `DOC-ENG-LOCALIZATION-07`, `DOC-ENG-LOCALIZATION-08`, `DOC-ENG-LOCALIZATION-09`, `DOC-ENG-LOCALIZATION-10`, `DOC-ENG-LOCALIZATION-11`, `DOC-ENG-LOCALIZATION-12`, `DOC-ENG-LOCALIZATION-13`, `DOC-ENG-LOCALIZATION-14`, `DOC-ENG-LOCALIZATION-15`, `DOC-ENG-LOCALIZATION-16`, `DOC-ENG-LOCALIZATION-17`، و `DOC-ENG-LOCALIZATION-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

LocalizationException (Locale/Translation/MissingKey).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.localization",
  "name": "Localization",
  "persian_name": "بومی‌سازی",
  "number": 95,
  "layer": 1,
  "phase": 1100,
  "group": "localization",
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

هنگام پیاده‌سازی یا ممیزی بومی‌سازی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-LOCALIZATION-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
