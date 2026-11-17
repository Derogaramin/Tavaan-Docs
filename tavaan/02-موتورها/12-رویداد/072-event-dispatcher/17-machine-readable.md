# 17. خوانای ماشین — توزیع‌کنندهٔ رویداد

> **شناسه:** DOC-ENG-EVENT-DISPATCHER-17 · **جزء:** توزیع‌کنندهٔ رویداد (Event Dispatcher) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ توزیع‌کنندهٔ رویداد

شناسهٔ یکتا: `engine.event-dispatcher`

```json
{
  "id": "engine.event-dispatcher",
  "name": "Event Dispatcher",
  "persian_name": "توزیع‌کنندهٔ رویداد",
  "number": 72,
  "layer": 2,
  "phase": 710,
  "group": "event",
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
