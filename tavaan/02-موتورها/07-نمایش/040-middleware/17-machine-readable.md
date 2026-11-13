# 17. خوانای ماشین — میان‌افزار

> **شناسه:** DOC-ENG-MIDDLEWARE-17 · **جزء:** میان‌افزار (Middleware) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ میان‌افزار

شناسهٔ یکتا: `engine.middleware`

```json
{
  "id": "engine.middleware",
  "name": "Middleware",
  "persian_name": "میان‌افزار",
  "number": 40,
  "layer": 2,
  "phase": 520,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.request",
    "engine.response"
  ],
  "swappable": false
}
```
