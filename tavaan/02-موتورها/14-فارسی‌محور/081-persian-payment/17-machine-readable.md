# 17. خوانای ماشین — پرداخت فارسی

> **شناسه:** DOC-ENG-PERSIAN-PAYMENT-17 · **جزء:** پرداخت فارسی (Persian Payment) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.persian-payment`

## مانیفست کامل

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

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.persian-payment` |
| name | Persian Payment |
| persian_name | پرداخت فارسی |
| contract | `EngineContract` |
| group | `persian-first` |
| profile | `shared و full` |
| survival | `vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
