# 17. خوانای ماشین — پایگاه داده

> **شناسه:** DOC-ENG-DATABASE-17 · **جزء:** پایگاه داده (Database) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.database`

## مانیفست کامل

```json
{
  "id": "engine.database",
  "name": "Database",
  "persian_name": "پایگاه داده",
  "number": 14,
  "layer": 2,
  "phase": 200,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.config"
  ],
  "swappable": true
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.database` |
| name | Database |
| persian_name | پایگاه داده |
| contract | `EngineContract` |
| group | `persistence` |
| profile | `shared و full` |
| survival | `vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
