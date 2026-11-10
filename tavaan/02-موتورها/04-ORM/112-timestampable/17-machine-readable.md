# 17. خوانای ماشین — زمان‌سنج

> **شناسه:** DOC-ENG-TIMESTAMPABLE-17 · **جزء:** زمان‌سنج (Timestampable) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ زمان‌سنج

شناسهٔ یکتا: `engine.timestampable`

```json
{
  "id": "engine.timestampable",
  "name": "Timestampable",
  "persian_name": "زمان‌سنج",
  "number": 112,
  "layer": 2,
  "phase": 340,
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
