# Agent.md — نما (View)

> **شناسه:** DOC-ENG-VIEW-AGENT · **جزء:** نما (View) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی نما است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** نما (View)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.view`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-VIEW-`
- **قرارداد:** `EngineContract`
- **گروه:** presentation · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-VIEW-01`, `DOC-ENG-VIEW-02`, `DOC-ENG-VIEW-03`, `DOC-ENG-VIEW-04`, `DOC-ENG-VIEW-05`, `DOC-ENG-VIEW-06`, `DOC-ENG-VIEW-07`, `DOC-ENG-VIEW-08`, `DOC-ENG-VIEW-09`, `DOC-ENG-VIEW-10`, `DOC-ENG-VIEW-11`, `DOC-ENG-VIEW-12`, `DOC-ENG-VIEW-13`, `DOC-ENG-VIEW-14`, `DOC-ENG-VIEW-15`, `DOC-ENG-VIEW-16`, `DOC-ENG-VIEW-17`، و `DOC-ENG-VIEW-AGENT` (این فایل).

## وابستگی‌ها

موتور 99 — Template Compiler (کامپایلر قالب)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.view",
  "name": "View",
  "persian_name": "نما",
  "number": 42,
  "layer": 2,
  "phase": 540,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.template-compiler"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی نما، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-VIEW-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
