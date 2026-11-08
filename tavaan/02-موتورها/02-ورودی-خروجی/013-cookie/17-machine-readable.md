# 17. خوانای ماشین — کوکی

> **شناسه:** DOC-ENG-COOKIE-17 · **جزء:** کوکی (Cookie) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ کوکی

شناسهٔ یکتا: `engine.cookie`

```json
{
  "id": "engine.cookie",
  "name": "Cookie",
  "persian_name": "کوکی",
  "number": 13,
  "layer": 2,
  "phase": 120,
  "group": "io",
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
