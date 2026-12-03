# 17. خوانای ماشین — اتوبوس رویداد

> **شناسه:** DOC-ENG-EVENT-BUS-17 · **جزء:** اتوبوس رویداد (Event Bus) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.event-bus`

## مانیفست کامل

```json
{
  "id": "engine.event-bus",
  "name": "Event Bus",
  "persian_name": "اتوبوس رویداد",
  "number": 71,
  "layer": 2,
  "phase": 700,
  "group": "event",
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
| id | `engine.event-bus` |
| name | Event Bus |
| persian_name | اتوبوس رویداد |
| contract | `EngineContract` |
| group | `event` |
| profile | `shared و full` |
| survival | `vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
