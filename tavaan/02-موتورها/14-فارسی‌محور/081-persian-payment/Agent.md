# Agent.md — پرداخت فارسی (Persian Payment)

> **شناسه:** DOC-ENG-PERSIAN-PAYMENT-AGENT · **جزء:** پرداخت فارسی (Persian Payment) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی پرداخت فارسی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** پرداخت فارسی (Persian Payment)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-payment`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-PERSIAN-PAYMENT-`
- **قرارداد:** `EngineContract`
- **گروه:** persian-first · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-PAYMENT-01`, `DOC-ENG-PERSIAN-PAYMENT-02`, `DOC-ENG-PERSIAN-PAYMENT-03`, `DOC-ENG-PERSIAN-PAYMENT-04`, `DOC-ENG-PERSIAN-PAYMENT-05`, `DOC-ENG-PERSIAN-PAYMENT-06`, `DOC-ENG-PERSIAN-PAYMENT-07`, `DOC-ENG-PERSIAN-PAYMENT-08`, `DOC-ENG-PERSIAN-PAYMENT-09`, `DOC-ENG-PERSIAN-PAYMENT-10`, `DOC-ENG-PERSIAN-PAYMENT-11`, `DOC-ENG-PERSIAN-PAYMENT-12`, `DOC-ENG-PERSIAN-PAYMENT-13`, `DOC-ENG-PERSIAN-PAYMENT-14`, `DOC-ENG-PERSIAN-PAYMENT-15`, `DOC-ENG-PERSIAN-PAYMENT-16`, `DOC-ENG-PERSIAN-PAYMENT-17`، و `DOC-ENG-PERSIAN-PAYMENT-AGENT` (این فایل).

## وابستگی‌ها

موتور 8 — Http Client (کلاینت HTTP)

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.persian-payment",
  "name": "Persian Payment",
  "persian_name": "پرداخت فارسی",
  "number": 81,
  "layer": 2,
  "phase": 840,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.http-client"
  ],
  "swappable": true
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی پرداخت فارسی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-PERSIAN-PAYMENT-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
