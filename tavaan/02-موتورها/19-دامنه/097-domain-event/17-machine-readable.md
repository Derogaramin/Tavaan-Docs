# 17. خوانای ماشین — رویداد دامنه

> **شناسه:** DOC-ENG-DOMAIN-EVENT-17 · **جزء:** رویداد دامنه (Domain Event) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.domain-event`

## مانیفست کامل

```json
{
  "id": "engine.domain-event",
  "name": "Domain Event",
  "persian_name": "رویداد دامنه",
  "number": 97,
  "layer": 2,
  "phase": 1120,
  "group": "domain",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.event-bus"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.domain-event` |
| name | Domain Event |
| persian_name | رویداد دامنه |
| contract | `EngineContract` |
| group | `domain` |
| profile | `shared و full` |
| survival | `vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
