# 17. خوانای ماشین — تحلیل‌گر ایستا

> **شناسه:** DOC-ENG-STATIC-ANALYZER-17 · **جزء:** تحلیل‌گر ایستا (Static Analyzer) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.static-analyzer`

## مانیفست کامل

```json
{
  "id": "engine.static-analyzer",
  "name": "Static Analyzer",
  "persian_name": "تحلیل‌گر ایستا",
  "number": 89,
  "layer": 2,
  "phase": 1040,
  "group": "code-quality",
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
| id | `engine.static-analyzer` |
| name | Static Analyzer |
| persian_name | تحلیل‌گر ایستا |
| contract | `EngineContract` |
| group | `code-quality` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
