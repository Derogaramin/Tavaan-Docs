# 17. خوانای ماشین — پیام‌های یک‌بارمصرف

> **شناسه:** DOC-ENG-FLASH-MESSAGES-17 · **جزء:** پیام‌های یک‌بارمصرف (Flash Messages) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.flash-messages`

## مانیفست کامل

```json
{
  "id": "engine.flash-messages",
  "name": "Flash Messages",
  "persian_name": "پیام‌های یک‌بارمصرف",
  "number": 104,
  "layer": 2,
  "phase": 570,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.session",
    "engine.view"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.flash-messages` |
| name | Flash Messages |
| persian_name | پیام‌های یک‌بارمصرف |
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
