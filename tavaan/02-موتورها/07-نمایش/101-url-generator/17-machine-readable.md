# 17. خوانای ماشین — تولیدکنندهٔ URL

> **شناسه:** DOC-ENG-URL-GENERATOR-17 · **جزء:** تولیدکنندهٔ URL (URL Generator) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.url-generator`

## مانیفست کامل

```json
{
  "id": "engine.url-generator",
  "name": "URL Generator",
  "persian_name": "تولیدکنندهٔ URL",
  "number": 101,
  "layer": 2,
  "phase": 535,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.router"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.url-generator` |
| name | URL Generator |
| persian_name | تولیدکنندهٔ URL |
| contract | `EngineContract` |
| group | `presentation` |
| profile | `shared و full` |
| survival | `vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
