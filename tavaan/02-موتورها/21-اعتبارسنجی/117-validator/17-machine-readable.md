# 17. خوانای ماشین — اعتبارسنج

> **شناسه:** DOC-ENG-VALIDATOR-17 · **جزء:** اعتبارسنج (Validator) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.validator`

## مانیفست کامل

```json
{
  "id": "engine.validator",
  "name": "Validator",
  "persian_name": "اعتبارسنج",
  "number": 117,
  "layer": 2,
  "phase": 390,
  "group": "validation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.error-bag"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.validator` |
| name | Validator |
| persian_name | اعتبارسنج |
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
