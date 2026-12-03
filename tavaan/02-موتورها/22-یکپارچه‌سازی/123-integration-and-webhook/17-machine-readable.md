# 17. خوانای ماشین — یکپارچه‌سازی و Webhook

> **شناسه:** DOC-ENG-INTEGRATION-AND-WEBHOOK-17 · **جزء:** یکپارچه‌سازی و Webhook (Integration & Webhook) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این موتور را ارائه می‌دهد.

## شناسهٔ یکتا

`engine.integration-and-webhook`

## مانیفست کامل

```json
{
  "id": "engine.integration-and-webhook",
  "name": "Integration & Webhook",
  "persian_name": "یکپارچه‌سازی و Webhook",
  "number": 123,
  "layer": 2,
  "phase": 690,
  "group": "integration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.http-client",
    "engine.secret",
    "engine.queue",
    "engine.outbox"
  ],
  "swappable": false
}
```

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `engine.integration-and-webhook` |
| name | Integration & Webhook |
| persian_name | یکپارچه‌سازی و Webhook |
| contract | `EngineContract` |
| group | `integration` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
