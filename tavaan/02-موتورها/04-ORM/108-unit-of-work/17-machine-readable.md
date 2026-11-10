# 17. خوانای ماشین — واحد کار

> **شناسه:** DOC-ENG-UNIT-OF-WORK-17 · **جزء:** واحد کار (Unit of Work) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ واحد کار

شناسهٔ یکتا: `engine.unit-of-work`

```json
{
  "id": "engine.unit-of-work",
  "name": "Unit of Work",
  "persian_name": "واحد کار",
  "number": 108,
  "layer": 2,
  "phase": 300,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.transaction",
    "engine.identity-map"
  ],
  "swappable": false
}
```
