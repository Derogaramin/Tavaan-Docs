# 17. خوانای ماشین — درایور کش APCu

> **شناسه:** DOC-ENG-APCU-CACHE-DRIVER-17 · **جزء:** درایور کش APCu (APCu Cache Driver) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.apcu-cache-driver`

## مانیفست کامل

```json
{
  "id": "engine.apcu-cache-driver",
  "name": "APCu Cache Driver",
  "persian_name": "درایور کش APCu",
  "number": 64,
  "layer": 1,
  "phase": 620,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.cache"
  ],
  "swappable": true
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.apcu-cache-driver` |
| name | APCu Cache Driver |
| persian_name | درایور کش APCu |
| contract | `EngineContract` |
| group | `cache` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
