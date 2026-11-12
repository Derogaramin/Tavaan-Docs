# 17. خوانای ماشین — ثبت‌گر

> **شناسه:** DOC-ENG-LOGGER-17 · **جزء:** ثبت‌گر (Logger) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ ثبت‌گر

شناسهٔ یکتا: `engine.logger`

```json
{
  "id": "engine.logger",
  "name": "Logger",
  "persian_name": "ثبت‌گر",
  "number": 33,
  "layer": 1,
  "phase": 450,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file"
  ],
  "swappable": false
}
```
