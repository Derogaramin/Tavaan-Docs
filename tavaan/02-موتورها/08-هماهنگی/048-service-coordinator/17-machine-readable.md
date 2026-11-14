# 17. خوانای ماشین — هماهنگ‌کنندهٔ سرویس

> **شناسه:** DOC-ENG-SERVICE-COORDINATOR-17 · **جزء:** هماهنگ‌کنندهٔ سرویس (Service Coordinator) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ هماهنگ‌کنندهٔ سرویس

شناسهٔ یکتا: `engine.service-coordinator`

```json
{
  "id": "engine.service-coordinator",
  "name": "Service Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ سرویس",
  "number": 48,
  "layer": 3,
  "phase": 930,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.container"
  ],
  "swappable": false
}
```
