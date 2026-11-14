# 17. خوانای ماشین — هماهنگ‌کنندهٔ مانیفست

> **شناسه:** DOC-ENG-MANIFEST-COORDINATOR-17 · **جزء:** هماهنگ‌کنندهٔ مانیفست (Manifest Coordinator) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ هماهنگ‌کنندهٔ مانیفست

شناسهٔ یکتا: `engine.manifest-coordinator`

```json
{
  "id": "engine.manifest-coordinator",
  "name": "Manifest Coordinator",
  "persian_name": "هماهنگ‌کنندهٔ مانیفست",
  "number": 49,
  "layer": 3,
  "phase": 940,
  "group": "orchestration",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file",
    "engine.config"
  ],
  "swappable": false
}
```
