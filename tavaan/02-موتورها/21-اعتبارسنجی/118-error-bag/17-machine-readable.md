# 17. خوانای ماشین — کیسهٔ خطا

> **شناسه:** DOC-ENG-ERROR-BAG-17 · **جزء:** کیسهٔ خطا (Error Bag) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.error-bag`

## مانیفست کامل

```json
{
  "id": "engine.error-bag",
  "name": "Error Bag",
  "persian_name": "کیسهٔ خطا",
  "number": 118,
  "layer": 1,
  "phase": 400,
  "group": "validation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.error-bag` |
| name | Error Bag |
| persian_name | کیسهٔ خطا |
| contract | `EngineContract` |
| group | `validation` |
| profile | `shared و full` |
| survival | `vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
