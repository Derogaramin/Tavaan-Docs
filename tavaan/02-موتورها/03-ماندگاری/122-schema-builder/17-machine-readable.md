# 17. خوانای ماشین — سازندهٔ طرح‌واره

> **شناسه:** DOC-ENG-SCHEMA-BUILDER-17 · **جزء:** سازندهٔ طرح‌واره (Schema Builder) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ سازندهٔ طرح‌واره

شناسهٔ یکتا: `engine.schema-builder`

```json
{
  "id": "engine.schema-builder",
  "name": "Schema Builder",
  "persian_name": "سازندهٔ طرح‌واره",
  "number": 122,
  "layer": 2,
  "phase": 205,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.database"
  ],
  "swappable": false
}
```
