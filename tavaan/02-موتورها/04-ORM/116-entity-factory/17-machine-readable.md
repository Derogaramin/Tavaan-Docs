# 17. خوانای ماشین — کارخانهٔ Entity

> **شناسه:** DOC-ENG-ENTITY-FACTORY-17 · **جزء:** کارخانهٔ Entity (Entity Factory) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.entity-factory`

## مانیفست کامل

```json
{
  "id": "engine.entity-factory",
  "name": "Entity Factory",
  "persian_name": "کارخانهٔ Entity",
  "number": 116,
  "layer": 1,
  "phase": 380,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.orm-core"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.entity-factory` |
| name | Entity Factory |
| persian_name | کارخانهٔ Entity |
| contract | `EngineContract` |
| group | `orm` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
