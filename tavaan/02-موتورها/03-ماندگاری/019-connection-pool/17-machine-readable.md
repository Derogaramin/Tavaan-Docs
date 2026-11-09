# 17. خوانای ماشین — استخر اتصال

> **شناسه:** DOC-ENG-CONNECTION-POOL-17 · **جزء:** استخر اتصال (Connection Pool) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ استخر اتصال

شناسهٔ یکتا: `engine.connection-pool`

```json
{
  "id": "engine.connection-pool",
  "name": "Connection Pool",
  "persian_name": "استخر اتصال",
  "number": 19,
  "layer": 2,
  "phase": 250,
  "group": "persistence",
  "profile": [
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.database"
  ],
  "swappable": false
}
```
