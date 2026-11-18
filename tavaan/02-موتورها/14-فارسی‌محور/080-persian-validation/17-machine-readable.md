# 17. خوانای ماشین — اعتبارسنجی فارسی

> **شناسه:** DOC-ENG-PERSIAN-VALIDATION-17 · **جزء:** اعتبارسنجی فارسی (Persian Validation) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ اعتبارسنجی فارسی

شناسهٔ یکتا: `engine.persian-validation`

```json
{
  "id": "engine.persian-validation",
  "name": "Persian Validation",
  "persian_name": "اعتبارسنجی فارسی",
  "number": 80,
  "layer": 1,
  "phase": 830,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.validator"
  ],
  "swappable": false
}
```
