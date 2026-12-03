# 17. خوانای ماشین — بومی‌سازی

> **شناسه:** DOC-ENG-LOCALIZATION-17 · **جزء:** بومی‌سازی (Localization) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.localization`

## مانیفست کامل

```json
{
  "id": "engine.localization",
  "name": "Localization",
  "persian_name": "بومی‌سازی",
  "number": 95,
  "layer": 1,
  "phase": 1100,
  "group": "localization",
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
| id | `engine.localization` |
| name | Localization |
| persian_name | بومی‌سازی |
| contract | `EngineContract` |
| group | `localization` |
| profile | `shared و full` |
| survival | `vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
