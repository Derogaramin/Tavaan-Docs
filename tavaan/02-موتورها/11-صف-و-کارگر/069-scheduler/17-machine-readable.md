# 17. خوانای ماشین — زمان‌بند

> **شناسه:** DOC-ENG-SCHEDULER-17 · **جزء:** زمان‌بند (Scheduler) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ زمان‌بند

شناسهٔ یکتا: `engine.scheduler`

```json
{
  "id": "engine.scheduler",
  "name": "Scheduler",
  "persian_name": "زمان‌بند",
  "number": 69,
  "layer": 2,
  "phase": 670,
  "group": "queue",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.queue"
  ],
  "swappable": false
}
```
