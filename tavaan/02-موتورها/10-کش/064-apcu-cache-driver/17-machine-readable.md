# 17. خوانای ماشین — درایور کش APCu

> **شناسه:** DOC-ENG-APCU-CACHE-DRIVER-17 · **جزء:** درایور کش APCu (APCu Cache Driver) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ درایور کش APCu

شناسهٔ یکتا: `engine.apcu-cache-driver`

```json
{
  "id": "engine.apcu-cache-driver",
  "name": "APCu Cache Driver",
  "persian_name": "درایور کش APCu",
  "number": 64,
  "layer": 1,
  "phase": 620,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.cache"
  ],
  "swappable": true
}
```
