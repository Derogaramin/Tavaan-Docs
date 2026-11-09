# 17. خوانای ماشین — مخزن

> **شناسه:** DOC-ENG-REPOSITORY-17 · **جزء:** مخزن (Repository) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ مخزن

شناسهٔ یکتا: `engine.repository`

```json
{
  "id": "engine.repository",
  "name": "Repository",
  "persian_name": "مخزن",
  "number": 18,
  "layer": 2,
  "phase": 240,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.query-builder",
    "engine.orm-core"
  ],
  "swappable": false
}
```
