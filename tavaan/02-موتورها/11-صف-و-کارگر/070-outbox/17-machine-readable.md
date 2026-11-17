# 17. خوانای ماشین — صندوق خروجی

> **شناسه:** DOC-ENG-OUTBOX-17 · **جزء:** صندوق خروجی (Outbox) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ صندوق خروجی

شناسهٔ یکتا: `engine.outbox`

```json
{
  "id": "engine.outbox",
  "name": "Outbox",
  "persian_name": "صندوق خروجی",
  "number": 70,
  "layer": 2,
  "phase": 680,
  "group": "queue",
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
