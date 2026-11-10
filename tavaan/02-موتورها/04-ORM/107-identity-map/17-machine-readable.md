# 17. خوانای ماشین — نگاشت هویت

> **شناسه:** DOC-ENG-IDENTITY-MAP-17 · **جزء:** نگاشت هویت (Identity Map) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ نگاشت هویت

شناسهٔ یکتا: `engine.identity-map`

```json
{
  "id": "engine.identity-map",
  "name": "Identity Map",
  "persian_name": "نگاشت هویت",
  "number": 107,
  "layer": 2,
  "phase": 290,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.orm-core"
  ],
  "swappable": false
}
```
