# Agent.md — اعداد فارسی (Persian Number)

> **شناسه:** DOC-ENG-PERSIAN-NUMBER-AGENT · **جزء:** اعداد فارسی (Persian Number) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی اعداد فارسی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** اعداد فارسی (Persian Number)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-number`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-PERSIAN-NUMBER-`
- **قرارداد:** `EngineContract`
- **گروه:** persian-first · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-NUMBER-01`, `DOC-ENG-PERSIAN-NUMBER-02`, `DOC-ENG-PERSIAN-NUMBER-03`, `DOC-ENG-PERSIAN-NUMBER-04`, `DOC-ENG-PERSIAN-NUMBER-05`, `DOC-ENG-PERSIAN-NUMBER-06`, `DOC-ENG-PERSIAN-NUMBER-07`, `DOC-ENG-PERSIAN-NUMBER-08`, `DOC-ENG-PERSIAN-NUMBER-09`, `DOC-ENG-PERSIAN-NUMBER-10`, `DOC-ENG-PERSIAN-NUMBER-11`, `DOC-ENG-PERSIAN-NUMBER-12`, `DOC-ENG-PERSIAN-NUMBER-13`, `DOC-ENG-PERSIAN-NUMBER-14`, `DOC-ENG-PERSIAN-NUMBER-15`, `DOC-ENG-PERSIAN-NUMBER-16`, `DOC-ENG-PERSIAN-NUMBER-17`، و `DOC-ENG-PERSIAN-NUMBER-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.persian-number",
  "name": "Persian Number",
  "persian_name": "اعداد فارسی",
  "number": 78,
  "layer": 0,
  "phase": 810,
  "group": "persian-first",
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

هنگام پیاده‌سازی یا ممیزی اعداد فارسی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-PERSIAN-NUMBER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
