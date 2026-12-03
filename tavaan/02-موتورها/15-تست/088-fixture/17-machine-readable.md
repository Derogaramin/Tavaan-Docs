# 17. خوانای ماشین — فیچر

> **شناسه:** DOC-ENG-FIXTURE-17 · **جزء:** فیچر (Fixture) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.fixture`

## مانیفست کامل

```json
{
  "id": "engine.fixture",
  "name": "Fixture",
  "persian_name": "فیچر",
  "number": 88,
  "layer": 1,
  "phase": 1030,
  "group": "testing",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.fixture` |
| name | Fixture |
| persian_name | فیچر |
| contract | `EngineContract` |
| group | `testing` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
