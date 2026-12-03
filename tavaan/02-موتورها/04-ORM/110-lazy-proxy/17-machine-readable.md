# 17. خوانای ماشین — پراکسی تنبل

> **شناسه:** DOC-ENG-LAZY-PROXY-17 · **جزء:** پراکسی تنبل (Lazy Proxy) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.lazy-proxy`

## مانیفست کامل

```json
{
  "id": "engine.lazy-proxy",
  "name": "Lazy Proxy",
  "persian_name": "پراکسی تنبل",
  "number": 110,
  "layer": 2,
  "phase": 320,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.relationship-manager"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.lazy-proxy` |
| name | Lazy Proxy |
| persian_name | پراکسی تنبل |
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
