# 17. خوانای ماشین — ذخیرهٔ رویداد

> **شناسه:** DOC-ENG-EVENT-STORE-17 · **جزء:** ذخیرهٔ رویداد (Event Store) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ ذخیرهٔ رویداد

شناسهٔ یکتا: `engine.event-store`

```json
{
  "id": "engine.event-store",
  "name": "Event Store",
  "persian_name": "ذخیرهٔ رویداد",
  "number": 73,
  "layer": 2,
  "phase": 720,
  "group": "event",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.database",
    "engine.event-bus"
  ],
  "swappable": false
}
```
