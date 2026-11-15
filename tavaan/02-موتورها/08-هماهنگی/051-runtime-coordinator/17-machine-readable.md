# 17. خوانای ماشین — هماهنگ‌کنندهٔ Runtime

> **شناسه:** DOC-ENG-RUNTIME-COORDINATOR-17 · **جزء:** هماهنگ‌کنندهٔ Runtime (Runtime Coordinator) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ هماهنگ‌کنندهٔ Runtime

شناسهٔ یکتا: `engine.runtime-coordinator`

```json
{
  "id": "engine.runtime-coordinator",
  "name": "Runtime Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ Runtime",
  "number": 51,
  "layer": 3,
  "phase": 960,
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
