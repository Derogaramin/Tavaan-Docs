# Agent.md — رشتهٔ فارسی (Persian String)

> **شناسه:** DOC-ENG-PERSIAN-STRING-AGENT · **جزء:** رشتهٔ فارسی (Persian String) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی رشتهٔ فارسی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** رشتهٔ فارسی (Persian String)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-string`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-PERSIAN-STRING-`
- **قرارداد:** `EngineContract`
- **گروه:** persian-first · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-STRING-01`, `DOC-ENG-PERSIAN-STRING-02`, `DOC-ENG-PERSIAN-STRING-03`, `DOC-ENG-PERSIAN-STRING-04`, `DOC-ENG-PERSIAN-STRING-05`, `DOC-ENG-PERSIAN-STRING-06`, `DOC-ENG-PERSIAN-STRING-07`, `DOC-ENG-PERSIAN-STRING-08`, `DOC-ENG-PERSIAN-STRING-09`, `DOC-ENG-PERSIAN-STRING-10`, `DOC-ENG-PERSIAN-STRING-11`, `DOC-ENG-PERSIAN-STRING-12`, `DOC-ENG-PERSIAN-STRING-13`, `DOC-ENG-PERSIAN-STRING-14`, `DOC-ENG-PERSIAN-STRING-15`, `DOC-ENG-PERSIAN-STRING-16`, `DOC-ENG-PERSIAN-STRING-17`، و `DOC-ENG-PERSIAN-STRING-AGENT` (این فایل).

## وابستگی‌ها

موتور 52 — String (رشته)

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.persian-string",
  "name": "Persian String",
  "persian_name": "رشتهٔ فارسی",
  "number": 79,
  "layer": 0,
  "phase": 820,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.string"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی رشتهٔ فارسی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-PERSIAN-STRING-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
