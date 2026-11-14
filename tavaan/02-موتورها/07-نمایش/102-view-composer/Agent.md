# Agent.md — آهنگر ویو (View Composer)

> **شناسه:** DOC-ENG-VIEW-COMPOSER-AGENT · **جزء:** آهنگر ویو (View Composer) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی آهنگر ویو است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** آهنگر ویو (View Composer)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.view-composer`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-VIEW-COMPOSER-`
- **قرارداد:** `EngineContract`
- **گروه:** presentation · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-VIEW-COMPOSER-01`, `DOC-ENG-VIEW-COMPOSER-02`, `DOC-ENG-VIEW-COMPOSER-03`, `DOC-ENG-VIEW-COMPOSER-04`, `DOC-ENG-VIEW-COMPOSER-05`, `DOC-ENG-VIEW-COMPOSER-06`, `DOC-ENG-VIEW-COMPOSER-07`, `DOC-ENG-VIEW-COMPOSER-08`, `DOC-ENG-VIEW-COMPOSER-09`, `DOC-ENG-VIEW-COMPOSER-10`, `DOC-ENG-VIEW-COMPOSER-11`, `DOC-ENG-VIEW-COMPOSER-12`, `DOC-ENG-VIEW-COMPOSER-13`, `DOC-ENG-VIEW-COMPOSER-14`, `DOC-ENG-VIEW-COMPOSER-15`, `DOC-ENG-VIEW-COMPOSER-16`, `DOC-ENG-VIEW-COMPOSER-17`، و `DOC-ENG-VIEW-COMPOSER-AGENT` (این فایل).

## وابستگی‌ها

موتور 42 — View (نما)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.view-composer",
  "name": "View Composer",
  "persian_name": "آهنگر ویو",
  "number": 102,
  "layer": 2,
  "phase": 545,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.view"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی آهنگر ویو، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-VIEW-COMPOSER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
