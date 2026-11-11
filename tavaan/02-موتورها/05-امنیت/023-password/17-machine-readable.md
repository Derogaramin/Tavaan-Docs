# 17. خوانای ماشین — رمز عبور

> **شناسه:** DOC-ENG-PASSWORD-17 · **جزء:** رمز عبور (Password) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ رمز عبور

شناسهٔ یکتا: `engine.password`

```json
{
  "id": "engine.password",
  "name": "Password",
  "persian_name": "رمز عبور",
  "number": 23,
  "layer": 2,
  "phase": 320,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.hashing"
  ],
  "swappable": false
}
```
