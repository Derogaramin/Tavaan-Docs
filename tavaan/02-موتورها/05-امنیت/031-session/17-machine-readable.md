# 17. خوانای ماشین — نشست

> **شناسه:** DOC-ENG-SESSION-17 · **جزء:** نشست (Session) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ نشست

شناسهٔ یکتا: `engine.session`

```json
{
  "id": "engine.session",
  "name": "Session",
  "persian_name": "نشست",
  "number": 31,
  "layer": 2,
  "phase": 400,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.cache"
  ],
  "swappable": false
}
```
