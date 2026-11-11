# 17. خوانای ماشین — کارخانهٔ Entity

> **شناسه:** DOC-ENG-ENTITY-FACTORY-17 · **جزء:** کارخانهٔ Entity (Entity Factory) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ کارخانهٔ Entity

شناسهٔ یکتا: `engine.entity-factory`

```json
{
  "id": "engine.entity-factory",
  "name": "Entity Factory",
  "persian_name": "کارخانهٔ Entity",
  "number": 116,
  "layer": 1,
  "phase": 380,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.orm-core"
  ],
  "swappable": false
}
```
