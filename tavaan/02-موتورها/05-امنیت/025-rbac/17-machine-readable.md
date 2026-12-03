# 17. خوانای ماشین — کنترل دسترسی مبتنی بر نقش

> **شناسه:** DOC-ENG-RBAC-17 · **جزء:** کنترل دسترسی مبتنی بر نقش (RBAC) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.rbac`

## مانیفست کامل

```json
{
  "id": "engine.rbac",
  "name": "RBAC",
  "persian_name": "کنترل دسترسی مبتنی بر نقش",
  "number": 25,
  "layer": 2,
  "phase": 340,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.auth"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.rbac` |
| name | RBAC |
| persian_name | کنترل دسترسی مبتنی بر نقش |
| contract | `EngineContract` |
| group | `security` |
| profile | `shared و full` |
| survival | `vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
