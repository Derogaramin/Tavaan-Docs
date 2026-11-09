# 17. خوانای ماشین — سازندهٔ کوئری

> **شناسه:** DOC-ENG-QUERY-BUILDER-17 · **جزء:** سازندهٔ کوئری (Query Builder) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ سازندهٔ کوئری

شناسهٔ یکتا: `engine.query-builder`

```json
{
  "id": "engine.query-builder",
  "name": "Query Builder",
  "persian_name": "سازندهٔ کوئری",
  "number": 15,
  "layer": 2,
  "phase": 210,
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
