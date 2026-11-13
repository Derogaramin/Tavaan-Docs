# Agent.md — تولیدکنندهٔ URL (URL Generator)

> **شناسه:** DOC-ENG-URL-GENERATOR-AGENT · **جزء:** تولیدکنندهٔ URL (URL Generator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی تولیدکنندهٔ URL است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** تولیدکنندهٔ URL (URL Generator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.url-generator`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-URL-GENERATOR-`
- **قرارداد:** `EngineContract`
- **گروه:** presentation · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-URL-GENERATOR-01`, `DOC-ENG-URL-GENERATOR-02`, `DOC-ENG-URL-GENERATOR-03`, `DOC-ENG-URL-GENERATOR-04`, `DOC-ENG-URL-GENERATOR-05`, `DOC-ENG-URL-GENERATOR-06`, `DOC-ENG-URL-GENERATOR-07`, `DOC-ENG-URL-GENERATOR-08`, `DOC-ENG-URL-GENERATOR-09`, `DOC-ENG-URL-GENERATOR-10`, `DOC-ENG-URL-GENERATOR-11`, `DOC-ENG-URL-GENERATOR-12`, `DOC-ENG-URL-GENERATOR-13`, `DOC-ENG-URL-GENERATOR-14`, `DOC-ENG-URL-GENERATOR-15`, `DOC-ENG-URL-GENERATOR-16`, `DOC-ENG-URL-GENERATOR-17`، و `DOC-ENG-URL-GENERATOR-AGENT` (این فایل).

## وابستگی‌ها

موتور 41 — Router (مسیریاب)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.url-generator",
  "name": "URL Generator",
  "persian_name": "تولیدکنندهٔ URL",
  "number": 101,
  "layer": 2,
  "phase": 535,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.router"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی تولیدکنندهٔ URL، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-URL-GENERATOR-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
