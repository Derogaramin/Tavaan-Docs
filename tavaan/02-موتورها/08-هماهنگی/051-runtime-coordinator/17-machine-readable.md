# 17. خوانای ماشین — هماهنگ‌کنندهٔ Runtime

> **شناسه:** DOC-ENG-RUNTIME-COORDINATOR-17 · **جزء:** هماهنگ‌کنندهٔ Runtime (Runtime Coordinator) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.runtime-coordinator`

## مانیفست کامل

```json
{
  "id": "engine.runtime-coordinator",
  "name": "Runtime Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ Runtime",
  "number": 51,
  "layer": 3,
  "phase": 960,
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
| id | `engine.runtime-coordinator` |
| name | Runtime Coordinator |
| persian_name | هماهنگ‌کنندهٔ Runtime |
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
