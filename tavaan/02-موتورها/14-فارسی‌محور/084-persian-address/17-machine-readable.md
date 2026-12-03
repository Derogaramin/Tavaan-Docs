# 17. خوانای ماشین — آدرس فارسی

> **شناسه:** DOC-ENG-PERSIAN-ADDRESS-17 · **جزء:** آدرس فارسی (Persian Address) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.persian-address`

## مانیفست کامل

```json
{
  "id": "engine.persian-address",
  "name": "Persian Address",
  "persian_name": "آدرس فارسی",
  "number": 84,
  "layer": 1,
  "phase": 870,
  "group": "persian-first",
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
| id | `engine.persian-address` |
| name | Persian Address |
| persian_name | آدرس فارسی |
| contract | `EngineContract` |
| group | `persian-first` |
| profile | `shared و full` |
| survival | `vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
