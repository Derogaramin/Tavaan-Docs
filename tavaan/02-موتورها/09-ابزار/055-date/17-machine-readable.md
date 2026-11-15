# 17. خوانای ماشین — تاریخ

> **شناسه:** DOC-ENG-DATE-17 · **جزء:** تاریخ (Date) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ تاریخ

شناسهٔ یکتا: `engine.date`

```json
{
  "id": "engine.date",
  "name": "Date",
  "persian_name": "تاریخ",
  "number": 55,
  "layer": 0,
  "phase": 180,
  "group": "utility",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.clock"
  ],
  "swappable": false
}
```
