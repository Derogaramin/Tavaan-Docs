# 17. خوانای ماشین — پیامک فارسی

> **شناسه:** DOC-ENG-PERSIAN-SMS-17 · **جزء:** پیامک فارسی (Persian SMS) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.persian-sms`

## مانیفست کامل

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

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.persian-sms` |
| name | Persian SMS |
| persian_name | پیامک فارسی |
| contract | `EngineContract` |
| group | `persian-first` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
