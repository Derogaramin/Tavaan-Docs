# 17. خوانای ماشین — اعتبارسنج

> **شناسه:** DOC-ENG-VALIDATOR-17 · **جزء:** اعتبارسنج (Validator) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ اعتبارسنج

شناسهٔ یکتا: `engine.validator`

```json
{
  "id": "engine.validator",
  "name": "Validator",
  "persian_name": "اعتبارسنج",
  "number": 117,
  "layer": 2,
  "phase": 390,
  "group": "validation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.error-bag"
  ],
  "swappable": false
}
```
