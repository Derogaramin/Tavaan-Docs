# 17. خوانای ماشین — صف

> **شناسه:** DOC-ENG-QUEUE-17 · **جزء:** صف (Queue) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ صف

شناسهٔ یکتا: `engine.queue`

```json
{
  "id": "engine.queue",
  "name": "Queue",
  "persian_name": "صف",
  "number": 67,
  "layer": 2,
  "phase": 650,
  "group": "queue",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.database"
  ],
  "swappable": false
}
```
