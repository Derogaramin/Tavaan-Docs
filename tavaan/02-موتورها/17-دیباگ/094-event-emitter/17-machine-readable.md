# 17. خوانای ماشین — صدورکنندهٔ رویداد

> **شناسه:** DOC-ENG-EVENT-EMITTER-17 · **جزء:** صدورکنندهٔ رویداد (Event Emitter) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ صدورکنندهٔ رویداد

شناسهٔ یکتا: `engine.event-emitter`

```json
{
  "id": "engine.event-emitter",
  "name": "Event Emitter",
  "persian_name": "صدورکنندهٔ رویداد",
  "number": 94,
  "layer": 2,
  "phase": 1090,
  "group": "debug",
  "profile": [
    "dev"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.event-bus"
  ],
  "swappable": false
}
```
