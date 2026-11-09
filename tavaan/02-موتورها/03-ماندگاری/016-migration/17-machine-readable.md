# 17. خوانای ماشین — مهاجرت

> **شناسه:** DOC-ENG-MIGRATION-17 · **جزء:** مهاجرت (Migration) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ مهاجرت

شناسهٔ یکتا: `engine.migration`

```json
{
  "id": "engine.migration",
  "name": "Migration",
  "persian_name": "مهاجرت",
  "number": 16,
  "layer": 2,
  "phase": 220,
  "group": "persistence",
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
