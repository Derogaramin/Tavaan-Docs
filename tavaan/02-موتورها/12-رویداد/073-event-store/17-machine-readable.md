# 17. خوانای ماشین — ذخیرهٔ رویداد

> **شناسه:** DOC-ENG-EVENT-STORE-17 · **جزء:** ذخیرهٔ رویداد (Event Store) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.event-store`

## مانیفست کامل

```json
{
  "id": "engine.event-store",
  "name": "Event Store",
  "persian_name": "ذخیرهٔ رویداد",
  "number": 73,
  "layer": 2,
  "phase": 720,
  "group": "event",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.database",
    "engine.event-bus"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.event-store` |
| name | Event Store |
| persian_name | ذخیرهٔ رویداد |
| contract | `EngineContract` |
| group | `event` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
