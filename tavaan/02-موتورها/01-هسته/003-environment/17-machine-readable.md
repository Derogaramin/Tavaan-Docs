# 17. خوانای ماشین — محیط

> **شناسه:** DOC-ENG-ENVIRONMENT-17 · **جزء:** محیط (Environment) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ محیط

شناسهٔ یکتا: `engine.environment`

```json
{
  "id": "engine.environment",
  "name": "Environment",
  "persian_name": "محیط",
  "number": 3,
  "layer": 0,
  "phase": 20,
  "group": "kernel",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.errorhandler"
  ],
  "swappable": false
}
```
