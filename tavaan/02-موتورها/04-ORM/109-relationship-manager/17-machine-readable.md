# 17. خوانای ماشین — مدیر رابطه

> **شناسه:** DOC-ENG-RELATIONSHIP-MANAGER-17 · **جزء:** مدیر رابطه (Relationship Manager) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ مدیر رابطه

شناسهٔ یکتا: `engine.relationship-manager`

```json
{
  "id": "engine.relationship-manager",
  "name": "Relationship Manager",
  "persian_name": "مدیر رابطه",
  "number": 109,
  "layer": 2,
  "phase": 310,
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
