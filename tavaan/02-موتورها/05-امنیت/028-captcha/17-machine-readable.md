# 17. خوانای ماشین — کپچا

> **شناسه:** DOC-ENG-CAPTCHA-17 · **جزء:** کپچا (Captcha) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ کپچا

شناسهٔ یکتا: `engine.captcha`

```json
{
  "id": "engine.captcha",
  "name": "Captcha",
  "persian_name": "کپچا",
  "number": 28,
  "layer": 2,
  "phase": 370,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.request"
  ],
  "swappable": false
}
```
