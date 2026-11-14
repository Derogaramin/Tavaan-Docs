# 17. خوانای ماشین — هماهنگ‌کنندهٔ معماری

> **شناسه:** DOC-ENG-ARCHITECTURE-COORDINATOR-17 · **جزء:** هماهنگ‌کنندهٔ معماری (Architecture Coordinator) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ هماهنگ‌کنندهٔ معماری

شناسهٔ یکتا: `engine.architecture-coordinator`

```json
{
  "id": "engine.architecture-coordinator",
  "name": "Architecture Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ معماری",
  "number": 45,
  "layer": 3,
  "phase": 900,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.container",
    "engine.manifest-coordinator"
  ],
  "swappable": false
}
```
