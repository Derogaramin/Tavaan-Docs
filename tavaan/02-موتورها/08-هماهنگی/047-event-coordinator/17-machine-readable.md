# 17. خوانای ماشین — هماهنگ‌کنندهٔ رویداد

> **شناسه:** DOC-ENG-EVENT-COORDINATOR-17 · **جزء:** هماهنگ‌کنندهٔ رویداد (Event Coordinator) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ هماهنگ‌کنندهٔ رویداد

شناسهٔ یکتا: `engine.event-coordinator`

```json
{
  "id": "engine.event-coordinator",
  "name": "Event Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ رویداد",
  "number": 47,
  "layer": 3,
  "phase": 920,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.event-bus"
  ],
  "swappable": false
}
```
