# 17. خوانای ماشین — بارگذار خودکار

> **شناسه:** DOC-ENG-AUTOLOADER-17 · **جزء:** بارگذار خودکار (Autoloader) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ بارگذار خودکار

شناسهٔ یکتا: `engine.autoloader`

```json
{
  "id": "engine.autoloader",
  "name": "Autoloader",
  "persian_name": "بارگذار خودکار",
  "number": 2,
  "layer": 0,
  "phase": 10,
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
