# Agent.md — پیامک فارسی (Persian SMS)

> **شناسه:** DOC-ENG-PERSIAN-SMS-AGENT · **جزء:** پیامک فارسی (Persian SMS) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی پیامک فارسی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** پیامک فارسی (Persian SMS)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-sms`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-PERSIAN-SMS-`
- **قرارداد:** `EngineContract`
- **گروه:** persian-first · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-SMS-01`, `DOC-ENG-PERSIAN-SMS-02`, `DOC-ENG-PERSIAN-SMS-03`, `DOC-ENG-PERSIAN-SMS-04`, `DOC-ENG-PERSIAN-SMS-05`, `DOC-ENG-PERSIAN-SMS-06`, `DOC-ENG-PERSIAN-SMS-07`, `DOC-ENG-PERSIAN-SMS-08`, `DOC-ENG-PERSIAN-SMS-09`, `DOC-ENG-PERSIAN-SMS-10`, `DOC-ENG-PERSIAN-SMS-11`, `DOC-ENG-PERSIAN-SMS-12`, `DOC-ENG-PERSIAN-SMS-13`, `DOC-ENG-PERSIAN-SMS-14`, `DOC-ENG-PERSIAN-SMS-15`, `DOC-ENG-PERSIAN-SMS-16`, `DOC-ENG-PERSIAN-SMS-17`، و `DOC-ENG-PERSIAN-SMS-AGENT` (این فایل).

## وابستگی‌ها

موتور 8 — Http Client (کلاینت HTTP)

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.persian-sms",
  "name": "Persian SMS",
  "persian_name": "پیامک فارسی",
  "number": 82,
  "layer": 2,
  "phase": 850,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.http-client"
  ],
  "swappable": true
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی پیامک فارسی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-PERSIAN-SMS-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
