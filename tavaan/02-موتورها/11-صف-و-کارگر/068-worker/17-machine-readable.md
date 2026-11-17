# 17. خوانای ماشین — کارگر

> **شناسه:** DOC-ENG-WORKER-17 · **جزء:** کارگر (Worker) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ کارگر

شناسهٔ یکتا: `engine.worker`

```json
{
  "id": "engine.worker",
  "name": "Worker",
  "persian_name": "کارگر",
  "number": 68,
  "layer": 3,
  "phase": 660,
  "group": "queue",
  "profile": [
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.queue"
  ],
  "swappable": false
}
```
