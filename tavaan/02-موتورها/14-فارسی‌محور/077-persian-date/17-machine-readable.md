# 17. خوانای ماشین — تقویم جلالی

> **شناسه:** DOC-ENG-PERSIAN-DATE-17 · **جزء:** تقویم جلالی (Persian Date) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ تقویم جلالی

شناسهٔ یکتا: `engine.persian-date`

```json
{
  "id": "engine.persian-date",
  "name": "Persian Date",
  "persian_name": "تقویم جلالی",
  "number": 77,
  "layer": 1,
  "phase": 800,
  "group": "persian-first",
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
