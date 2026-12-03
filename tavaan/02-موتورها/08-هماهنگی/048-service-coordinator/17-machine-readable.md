# 17. خوانای ماشین — هماهنگ‌کنندهٔ سرویس

> **شناسه:** DOC-ENG-SERVICE-COORDINATOR-17 · **جزء:** هماهنگ‌کنندهٔ سرویس (Service Coordinator) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.service-coordinator`

## مانیفست کامل

```json
{
  "id": "engine.service-coordinator",
  "name": "Service Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ سرویس",
  "number": 48,
  "layer": 3,
  "phase": 930,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.container"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.service-coordinator` |
| name | Service Coordinator |
| persian_name | هماهنگ‌کنندهٔ سرویس |
| contract | `EngineContract` |
| group | `orchestration` |
| profile | `shared و full` |
| survival | `vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
