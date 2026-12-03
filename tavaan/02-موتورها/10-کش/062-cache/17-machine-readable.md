# 17. خوانای ماشین — کش

> **شناسه:** DOC-ENG-CACHE-17 · **جزء:** کش (Cache) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.cache`

## مانیفست کامل

```json
{
  "id": "engine.cache",
  "name": "Cache",
  "persian_name": "کش",
  "number": 62,
  "layer": 1,
  "phase": 600,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": true
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.cache` |
| name | Cache |
| persian_name | کش |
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
