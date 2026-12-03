# 17. خوانای ماشین — زمان‌سنج

> **شناسه:** DOC-ENG-TIMESTAMPABLE-17 · **جزء:** زمان‌سنج (Timestampable) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.timestampable`

## مانیفست کامل

```json
{
  "id": "engine.timestampable",
  "name": "Timestampable",
  "persian_name": "زمان‌سنج",
  "number": 112,
  "layer": 2,
  "phase": 340,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.orm-core"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.timestampable` |
| name | Timestampable |
| persian_name | زمان‌سنج |
| contract | `EngineContract` |
| group | `orm` |
| profile | `shared و full` |
| survival | `vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
