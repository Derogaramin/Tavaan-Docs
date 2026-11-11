# 17. خوانای ماشین — احراز هویت

> **شناسه:** DOC-ENG-AUTH-17 · **جزء:** احراز هویت (Auth) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ احراز هویت

شناسهٔ یکتا: `engine.auth`

```json
{
  "id": "engine.auth",
  "name": "Auth",
  "persian_name": "احراز هویت",
  "number": 24,
  "layer": 2,
  "phase": 330,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.password",
    "engine.session"
  ],
  "swappable": false
}
```
