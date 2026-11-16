# 17. خوانای ماشین — درایور کش Redis

> **شناسه:** DOC-ENG-REDIS-CACHE-DRIVER-17 · **جزء:** درایور کش Redis (Redis Cache Driver) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ درایور کش Redis

شناسهٔ یکتا: `engine.redis-cache-driver`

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
