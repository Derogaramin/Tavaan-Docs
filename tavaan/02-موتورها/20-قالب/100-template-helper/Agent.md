# Agent.md — کمکی قالب (Template Helper)

> **شناسه:** DOC-ENG-TEMPLATE-HELPER-AGENT · **جزء:** کمکی قالب (Template Helper) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی کمکی قالب است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** کمکی قالب (Template Helper)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.template-helper`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-TEMPLATE-HELPER-`
- **قرارداد:** `EngineContract`
- **گروه:** template · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-TEMPLATE-HELPER-01`, `DOC-ENG-TEMPLATE-HELPER-02`, `DOC-ENG-TEMPLATE-HELPER-03`, `DOC-ENG-TEMPLATE-HELPER-04`, `DOC-ENG-TEMPLATE-HELPER-05`, `DOC-ENG-TEMPLATE-HELPER-06`, `DOC-ENG-TEMPLATE-HELPER-07`, `DOC-ENG-TEMPLATE-HELPER-08`, `DOC-ENG-TEMPLATE-HELPER-09`, `DOC-ENG-TEMPLATE-HELPER-10`, `DOC-ENG-TEMPLATE-HELPER-11`, `DOC-ENG-TEMPLATE-HELPER-12`, `DOC-ENG-TEMPLATE-HELPER-13`, `DOC-ENG-TEMPLATE-HELPER-14`, `DOC-ENG-TEMPLATE-HELPER-15`, `DOC-ENG-TEMPLATE-HELPER-16`, `DOC-ENG-TEMPLATE-HELPER-17`، و `DOC-ENG-TEMPLATE-HELPER-AGENT` (این فایل).

## وابستگی‌ها

موتور 42 — View (نما)

## استثناهای اختصاصی

TemplateException (Compile/Partial/Inheritance).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.template-helper",
  "name": "Template Helper",
  "persian_name": "کمکی قالب",
  "number": 100,
  "layer": 2,
  "phase": 1150,
  "group": "template",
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

هنگام پیاده‌سازی یا ممیزی کمکی قالب، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-TEMPLATE-HELPER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
