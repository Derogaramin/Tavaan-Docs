# Agent.md — پست فارسی (Persian Post)

> **شناسه:** DOC-ENG-PERSIAN-POST-AGENT · **جزء:** پست فارسی (Persian Post) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی پست فارسی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** پست فارسی (Persian Post)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-post`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-PERSIAN-POST-`
- **قرارداد:** `EngineContract`
- **گروه:** persian-first · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-POST-01`, `DOC-ENG-PERSIAN-POST-02`, `DOC-ENG-PERSIAN-POST-03`, `DOC-ENG-PERSIAN-POST-04`, `DOC-ENG-PERSIAN-POST-05`, `DOC-ENG-PERSIAN-POST-06`, `DOC-ENG-PERSIAN-POST-07`, `DOC-ENG-PERSIAN-POST-08`, `DOC-ENG-PERSIAN-POST-09`, `DOC-ENG-PERSIAN-POST-10`, `DOC-ENG-PERSIAN-POST-11`, `DOC-ENG-PERSIAN-POST-12`, `DOC-ENG-PERSIAN-POST-13`, `DOC-ENG-PERSIAN-POST-14`, `DOC-ENG-PERSIAN-POST-15`, `DOC-ENG-PERSIAN-POST-16`, `DOC-ENG-PERSIAN-POST-17`، و `DOC-ENG-PERSIAN-POST-AGENT` (این فایل).

## وابستگی‌ها

موتور 8 — Http Client (کلاینت HTTP)

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.persian-post",
  "name": "Persian Post",
  "persian_name": "پست فارسی",
  "number": 83,
  "layer": 2,
  "phase": 860,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.http-client"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی پست فارسی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-PERSIAN-POST-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
