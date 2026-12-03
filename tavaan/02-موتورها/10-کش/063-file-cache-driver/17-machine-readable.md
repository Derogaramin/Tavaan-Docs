# 17. خوانای ماشین — درایور کش فایل

> **شناسه:** DOC-ENG-FILE-CACHE-DRIVER-17 · **جزء:** درایور کش فایل (File Cache Driver) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.file-cache-driver`

## مانیفست کامل

```json
{
  "id": "engine.file-cache-driver",
  "name": "File Cache Driver",
  "persian_name": "درایور کش فایل",
  "number": 63,
  "layer": 1,
  "phase": 610,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.cache",
    "engine.file"
  ],
  "swappable": true
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.file-cache-driver` |
| name | File Cache Driver |
| persian_name | درایور کش فایل |
| contract | `EngineContract` |
| group | `cache` |
| profile | `shared و full` |
| survival | `vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
