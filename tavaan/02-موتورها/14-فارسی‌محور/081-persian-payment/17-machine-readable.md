# 17. خوانای ماشین — پرداخت فارسی

> **شناسه:** DOC-ENG-PERSIAN-PAYMENT-17 · **جزء:** پرداخت فارسی (Persian Payment) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ پرداخت فارسی

شناسهٔ یکتا: `engine.persian-payment`

```json
{
  "id": "engine.persian-payment",
  "name": "Persian Payment",
  "persian_name": "پرداخت فارسی",
  "number": 81,
  "layer": 2,
  "phase": 840,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.http-client"
  ],
  "swappable": true
}
```
