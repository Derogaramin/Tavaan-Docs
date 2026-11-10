# 17. خوانای ماشین — هیدراتور

> **شناسه:** DOC-ENG-HYDRATOR-17 · **جزء:** هیدراتور (Hydrator) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ هیدراتور

شناسهٔ یکتا: `engine.hydrator`

```json
{
  "id": "engine.hydrator",
  "name": "Hydrator",
  "persian_name": "هیدراتور",
  "number": 106,
  "layer": 2,
  "phase": 280,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.orm-core"
  ],
  "swappable": false
}
```
