# 17. خوانای ماشین — محدودیت نرخ

> **شناسه:** DOC-ENG-RATE-LIMIT-17 · **جزء:** محدودیت نرخ (Rate Limit) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ محدودیت نرخ

شناسهٔ یکتا: `engine.rate-limit`

```json
{
  "id": "engine.rate-limit",
  "name": "Rate Limit",
  "persian_name": "محدودیت نرخ",
  "number": 27,
  "layer": 2,
  "phase": 360,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.cache"
  ],
  "swappable": false
}
```
