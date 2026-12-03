# 17. خوانای ماشین — دیباگ

> **شناسه:** DOC-ENG-DEBUG-17 · **جزء:** دیباگ (Debug) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.debug`

## مانیفست کامل

```json
{
  "id": "engine.debug",
  "name": "Debug",
  "persian_name": "دیباگ",
  "number": 92,
  "layer": 2,
  "phase": 1070,
  "group": "debug",
  "profile": [
    "dev"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.container"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.debug` |
| name | Debug |
| persian_name | دیباگ |
| contract | `EngineContract` |
| group | `debug` |
| profile | `dev` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
