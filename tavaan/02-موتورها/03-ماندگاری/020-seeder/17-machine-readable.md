# 17. خوانای ماشین — دادهٔ اولیه

> **شناسه:** DOC-ENG-SEEDER-17 · **جزء:** دادهٔ اولیه (Seeder) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.seeder`

## مانیفست کامل

```json
{
  "id": "engine.seeder",
  "name": "Seeder",
  "persian_name": "دادهٔ اولیه",
  "number": 20,
  "layer": 2,
  "phase": 260,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.database"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.seeder` |
| name | Seeder |
| persian_name | دادهٔ اولیه |
| contract | `EngineContract` |
| group | `persistence` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
