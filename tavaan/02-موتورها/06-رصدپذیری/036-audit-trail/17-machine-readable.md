# 17. خوانای ماشین — رد ممیزی

> **شناسه:** DOC-ENG-AUDIT-TRAIL-17 · **جزء:** رد ممیزی (Audit Trail) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.audit-trail`

## مانیفست کامل

```json
{
  "id": "engine.audit-trail",
  "name": "Audit Trail",
  "persian_name": "رد ممیزی",
  "number": 36,
  "layer": 2,
  "phase": 480,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.logger",
    "engine.audit"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.audit-trail` |
| name | Audit Trail |
| persian_name | رد ممیزی |
| contract | `EngineContract` |
| group | `observability` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
