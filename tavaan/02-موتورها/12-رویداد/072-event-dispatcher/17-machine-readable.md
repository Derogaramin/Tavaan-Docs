# 17. خوانای ماشین — توزیع‌کنندهٔ رویداد

> **شناسه:** DOC-ENG-EVENT-DISPATCHER-17 · **جزء:** توزیع‌کنندهٔ رویداد (Event Dispatcher) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.event-dispatcher`

## مانیفست کامل

```json
{
  "id": "engine.event-dispatcher",
  "name": "Event Dispatcher",
  "persian_name": "توزیع‌کنندهٔ رویداد",
  "number": 72,
  "layer": 2,
  "phase": 710,
  "group": "event",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.event-bus"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.event-dispatcher` |
| name | Event Dispatcher |
| persian_name | توزیع‌کنندهٔ رویداد |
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
