# 17. خوانای ماشین — محافظت CSRF

> **شناسه:** DOC-ENG-CSRF-17 · **جزء:** محافظت CSRF (CSRF) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ محافظت CSRF

شناسهٔ یکتا: `engine.csrf`

```json
{
  "id": "engine.csrf",
  "name": "CSRF",
  "persian_name": "محافظت CSRF",
  "number": 26,
  "layer": 2,
  "phase": 350,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.session"
  ],
  "swappable": false
}
```
