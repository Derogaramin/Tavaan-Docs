# 17. خوانای ماشین — پیامک فارسی

> **شناسه:** DOC-ENG-PERSIAN-SMS-17 · **جزء:** پیامک فارسی (Persian SMS) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ پیامک فارسی

شناسهٔ یکتا: `engine.persian-sms`

```json
{
  "id": "engine.persian-sms",
  "name": "Persian SMS",
  "persian_name": "پیامک فارسی",
  "number": 82,
  "layer": 2,
  "phase": 850,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.http-client"
  ],
  "swappable": true
}
```
