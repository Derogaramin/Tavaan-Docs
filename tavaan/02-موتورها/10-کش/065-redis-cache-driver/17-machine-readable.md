# 17. خوانای ماشین — درایور کش Redis

> **شناسه:** DOC-ENG-REDIS-CACHE-DRIVER-17 · **جزء:** درایور کش Redis (Redis Cache Driver) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.redis-cache-driver`

## مانیفست کامل

```json
{
  "id": "engine.redis-cache-driver",
  "name": "Redis Cache Driver",
  "persian_name": "درایور کش Redis",
  "number": 65,
  "layer": 2,
  "phase": 630,
  "group": "cache",
  "profile": [
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.cache"
  ],
  "swappable": true
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.redis-cache-driver` |
| name | Redis Cache Driver |
| persian_name | درایور کش Redis |
| contract | `EngineContract` |
| group | `cache` |
| profile | `full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
