# 17. خوانای ماشین — واحد کار

> **شناسه:** DOC-ENG-UNIT-OF-WORK-17 · **جزء:** واحد کار (Unit of Work) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.unit-of-work`

## مانیفست کامل

```json
{
  "id": "engine.unit-of-work",
  "name": "Unit of Work",
  "persian_name": "واحد کار",
  "number": 108,
  "layer": 2,
  "phase": 300,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.transaction",
    "engine.identity-map"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.unit-of-work` |
| name | Unit of Work |
| persian_name | واحد کار |
| contract | `EngineContract` |
| group | `orm` |
| profile | `shared و full` |
| survival | `vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
