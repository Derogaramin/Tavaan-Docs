# Agent.md — کامپایلر قالب (Template Compiler)

> **شناسه:** DOC-ENG-TEMPLATE-COMPILER-AGENT · **جزء:** کامپایلر قالب (Template Compiler) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی کامپایلر قالب است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** کامپایلر قالب (Template Compiler)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.template-compiler`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-TEMPLATE-COMPILER-`
- **قرارداد:** `EngineContract`
- **گروه:** template · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-TEMPLATE-COMPILER-01`, `DOC-ENG-TEMPLATE-COMPILER-02`, `DOC-ENG-TEMPLATE-COMPILER-03`, `DOC-ENG-TEMPLATE-COMPILER-04`, `DOC-ENG-TEMPLATE-COMPILER-05`, `DOC-ENG-TEMPLATE-COMPILER-06`, `DOC-ENG-TEMPLATE-COMPILER-07`, `DOC-ENG-TEMPLATE-COMPILER-08`, `DOC-ENG-TEMPLATE-COMPILER-09`, `DOC-ENG-TEMPLATE-COMPILER-10`, `DOC-ENG-TEMPLATE-COMPILER-11`, `DOC-ENG-TEMPLATE-COMPILER-12`, `DOC-ENG-TEMPLATE-COMPILER-13`, `DOC-ENG-TEMPLATE-COMPILER-14`, `DOC-ENG-TEMPLATE-COMPILER-15`, `DOC-ENG-TEMPLATE-COMPILER-16`, `DOC-ENG-TEMPLATE-COMPILER-17`، و `DOC-ENG-TEMPLATE-COMPILER-AGENT` (این فایل).

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

TemplateException (Compile/Partial/Inheritance).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.template-compiler",
  "name": "Template Compiler",
  "persian_name": "کامپایلر قالب",
  "number": 99,
  "layer": 2,
  "phase": 1140,
  "group": "template",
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

هنگام پیاده‌سازی یا ممیزی کامپایلر قالب، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-TEMPLATE-COMPILER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
