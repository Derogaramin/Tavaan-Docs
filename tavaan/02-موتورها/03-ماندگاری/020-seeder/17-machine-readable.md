# 17. خوانای ماشین — دادهٔ اولیه

> **شناسه:** DOC-ENG-SEEDER-17 · **جزء:** دادهٔ اولیه (Seeder) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ دادهٔ اولیه

شناسهٔ یکتا: `engine.seeder`

```json
{
  "id": "engine.seeder",
  "name": "Seeder",
  "persian_name": "دادهٔ اولیه",
  "number": 20,
  "layer": 2,
  "phase": 260,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.database"
  ],
  "swappable": false
}
```
