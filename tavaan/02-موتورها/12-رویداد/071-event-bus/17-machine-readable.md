# 17. خوانای ماشین — اتوبوس رویداد

> **شناسه:** DOC-ENG-EVENT-BUS-17 · **جزء:** اتوبوس رویداد (Event Bus) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ اتوبوس رویداد

شناسهٔ یکتا: `engine.event-bus`

```json
{
  "id": "engine.event-bus",
  "name": "Event Bus",
  "persian_name": "اتوبوس رویداد",
  "number": 71,
  "layer": 2,
  "phase": 700,
  "group": "event",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": false
}
```
