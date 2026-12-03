# 17. خوانای ماشین — استخر اتصال

> **شناسه:** DOC-ENG-CONNECTION-POOL-17 · **جزء:** استخر اتصال (Connection Pool) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.connection-pool`

## مانیفست کامل

```json
{
  "id": "engine.connection-pool",
  "name": "Connection Pool",
  "persian_name": "استخر اتصال",
  "number": 19,
  "layer": 2,
  "phase": 250,
  "group": "persistence",
  "profile": [
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.database"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.connection-pool` |
| name | Connection Pool |
| persian_name | استخر اتصال |
| contract | `EngineContract` |
| group | `persistence` |
| profile | `full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
