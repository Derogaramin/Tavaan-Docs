# Agent.md — سازندهٔ فرم (Form Builder)

> **شناسه:** DOC-ENG-FORM-BUILDER-AGENT · **جزء:** سازندهٔ فرم (Form Builder) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی سازندهٔ فرم است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** سازندهٔ فرم (Form Builder)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.form-builder`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-FORM-BUILDER-`
- **قرارداد:** `EngineContract`
- **گروه:** presentation · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-FORM-BUILDER-01`, `DOC-ENG-FORM-BUILDER-02`, `DOC-ENG-FORM-BUILDER-03`, `DOC-ENG-FORM-BUILDER-04`, `DOC-ENG-FORM-BUILDER-05`, `DOC-ENG-FORM-BUILDER-06`, `DOC-ENG-FORM-BUILDER-07`, `DOC-ENG-FORM-BUILDER-08`, `DOC-ENG-FORM-BUILDER-09`, `DOC-ENG-FORM-BUILDER-10`, `DOC-ENG-FORM-BUILDER-11`, `DOC-ENG-FORM-BUILDER-12`, `DOC-ENG-FORM-BUILDER-13`, `DOC-ENG-FORM-BUILDER-14`, `DOC-ENG-FORM-BUILDER-15`, `DOC-ENG-FORM-BUILDER-16`, `DOC-ENG-FORM-BUILDER-17`، و `DOC-ENG-FORM-BUILDER-AGENT` (این فایل).

## وابستگی‌ها

موتور 42 — View (نما)، موتور 117 — Validator (اعتبارسنج)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.form-builder",
  "name": "Form Builder",
  "persian_name": "سازندهٔ فرم",
  "number": 103,
  "layer": 2,
  "phase": 565,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.view",
    "engine.validator"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی سازندهٔ فرم، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-FORM-BUILDER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
