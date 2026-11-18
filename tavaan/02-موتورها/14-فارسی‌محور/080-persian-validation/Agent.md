# Agent.md — اعتبارسنجی فارسی (Persian Validation)

> **شناسه:** DOC-ENG-PERSIAN-VALIDATION-AGENT · **جزء:** اعتبارسنجی فارسی (Persian Validation) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی اعتبارسنجی فارسی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** اعتبارسنجی فارسی (Persian Validation)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-validation`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-PERSIAN-VALIDATION-`
- **قرارداد:** `EngineContract`
- **گروه:** persian-first · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-VALIDATION-01`, `DOC-ENG-PERSIAN-VALIDATION-02`, `DOC-ENG-PERSIAN-VALIDATION-03`, `DOC-ENG-PERSIAN-VALIDATION-04`, `DOC-ENG-PERSIAN-VALIDATION-05`, `DOC-ENG-PERSIAN-VALIDATION-06`, `DOC-ENG-PERSIAN-VALIDATION-07`, `DOC-ENG-PERSIAN-VALIDATION-08`, `DOC-ENG-PERSIAN-VALIDATION-09`, `DOC-ENG-PERSIAN-VALIDATION-10`, `DOC-ENG-PERSIAN-VALIDATION-11`, `DOC-ENG-PERSIAN-VALIDATION-12`, `DOC-ENG-PERSIAN-VALIDATION-13`, `DOC-ENG-PERSIAN-VALIDATION-14`, `DOC-ENG-PERSIAN-VALIDATION-15`, `DOC-ENG-PERSIAN-VALIDATION-16`, `DOC-ENG-PERSIAN-VALIDATION-17`، و `DOC-ENG-PERSIAN-VALIDATION-AGENT` (این فایل).

## وابستگی‌ها

موتور 117 — Validator (اعتبارسنج)

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.persian-validation",
  "name": "Persian Validation",
  "persian_name": "اعتبارسنجی فارسی",
  "number": 80,
  "layer": 1,
  "phase": 830,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.validator"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی اعتبارسنجی فارسی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-PERSIAN-VALIDATION-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
