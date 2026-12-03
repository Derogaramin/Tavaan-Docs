# 17. خوانای ماشین — پیش‌بارگذاری

> **شناسه:** DOC-ENG-PRELOAD-17 · **جزء:** پیش‌بارگذاری (Preload) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.preload`

## مانیفست کامل

```json
{
  "id": "engine.preload",
  "name": "Preload",
  "persian_name": "پیش‌بارگذاری",
  "number": 75,
  "layer": 2,
  "phase": 740,
  "group": "server",
  "profile": [
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.file"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.preload` |
| name | Preload |
| persian_name | پیش‌بارگذاری |
| contract | `EngineContract` |
| group | `server` |
| profile | `full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
