# 17. خوانای ماشین — هماهنگ‌کنندهٔ منابع

> **شناسه:** DOC-ENG-RESOURCE-COORDINATOR-17 · **جزء:** هماهنگ‌کنندهٔ منابع (Resource Coordinator) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ هماهنگ‌کنندهٔ منابع

شناسهٔ یکتا: `engine.resource-coordinator`

```json
{
  "id": "engine.resource-coordinator",
  "name": "Resource Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ منابع",
  "number": 50,
  "layer": 3,
  "phase": 950,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.config"
  ],
  "swappable": false
}
```
