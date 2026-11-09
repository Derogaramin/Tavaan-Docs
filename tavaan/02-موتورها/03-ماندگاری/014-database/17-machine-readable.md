# 17. خوانای ماشین — پایگاه داده

> **شناسه:** DOC-ENG-DATABASE-17 · **جزء:** پایگاه داده (Database) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ پایگاه داده

شناسهٔ یکتا: `engine.database`

```json
{
  "id": "engine.database",
  "name": "Database",
  "persian_name": "پایگاه داده",
  "number": 14,
  "layer": 2,
  "phase": 200,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.config"
  ],
  "swappable": true
}
```
