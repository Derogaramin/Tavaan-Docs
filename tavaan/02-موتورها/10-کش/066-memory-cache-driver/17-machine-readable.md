# 17. خوانای ماشین — درایور کش حافظه

> **شناسه:** DOC-ENG-MEMORY-CACHE-DRIVER-17 · **جزء:** درایور کش حافظه (Memory Cache Driver) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ درایور کش حافظه

شناسهٔ یکتا: `engine.memory-cache-driver`

```json
{
  "id": "engine.memory-cache-driver",
  "name": "Memory Cache Driver",
  "persian_name": "درایور کش حافظه",
  "number": 66,
  "layer": 1,
  "phase": 640,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.cache"
  ],
  "swappable": true
}
```
