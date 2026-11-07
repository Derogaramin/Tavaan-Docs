# 17. خوانای ماشین — مدیریت خطا

> **شناسه:** DOC-ENG-ERRORHANDLER-17 · **جزء:** مدیریت خطا (ErrorHandler) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ مدیریت خطا

شناسهٔ یکتا: `engine.errorhandler`

```json
{
  "id": "engine.errorhandler",
  "name": "ErrorHandler",
  "persian_name": "مدیریت خطا",
  "number": 1,
  "layer": 0,
  "phase": 0,
  "group": "kernel",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": false
}
```
