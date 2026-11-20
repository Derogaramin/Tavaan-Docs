# 17. خوانای ماشین — دیباگ

> **شناسه:** DOC-ENG-DEBUG-17 · **جزء:** دیباگ (Debug) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ دیباگ

شناسهٔ یکتا: `engine.debug`

```json
{
  "id": "engine.debug",
  "name": "Debug",
  "persian_name": "دیباگ",
  "number": 92,
  "layer": 2,
  "phase": 1070,
  "group": "debug",
  "profile": [
    "dev"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.container"
  ],
  "swappable": false
}
```
