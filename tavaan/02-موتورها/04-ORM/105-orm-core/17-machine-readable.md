# 17. خوانای ماشین — هستهٔ ORM

> **شناسه:** DOC-ENG-ORM-CORE-17 · **جزء:** هستهٔ ORM (ORM Core) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ هستهٔ ORM

شناسهٔ یکتا: `engine.orm-core`

```json
{
  "id": "engine.orm-core",
  "name": "ORM Core",
  "persian_name": "هستهٔ ORM",
  "number": 105,
  "layer": 2,
  "phase": 270,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.database",
    "engine.query-builder"
  ],
  "swappable": false
}
```
