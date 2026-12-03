# 17. خوانای ماشین — هماهنگ‌کنندهٔ نقش و سطح

> **شناسه:** DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-17 · **جزء:** هماهنگ‌کنندهٔ نقش و سطح (Role & Level Coordinator) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.role-and-level-coordinator`

## مانیفست کامل

```json
{
  "id": "engine.role-and-level-coordinator",
  "name": "Role & Level Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ نقش و سطح",
  "number": 46,
  "layer": 3,
  "phase": 910,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.rbac",
    "engine.auth"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.role-and-level-coordinator` |
| name | Role & Level Coordinator |
| persian_name | هماهنگ‌کنندهٔ نقش و سطح |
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
