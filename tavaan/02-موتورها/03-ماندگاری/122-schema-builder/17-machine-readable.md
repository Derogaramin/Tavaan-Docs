# 17. خوانای ماشین — سازندهٔ طرح‌واره

> **شناسه:** DOC-ENG-SCHEMA-BUILDER-17 · **جزء:** سازندهٔ طرح‌واره (Schema Builder) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.schema-builder`

## مانیفست کامل

```json
{
  "id": "engine.schema-builder",
  "name": "Schema Builder",
  "persian_name": "سازندهٔ طرح‌واره",
  "number": 122,
  "layer": 2,
  "phase": 205,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.database"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.schema-builder` |
| name | Schema Builder |
| persian_name | سازندهٔ طرح‌واره |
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
