# 17. خوانای ماشین — درایور نشست

> **شناسه:** DOC-ENG-SESSION-DRIVER-17 · **جزء:** درایور نشست (Session Driver) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ درایور نشست

شناسهٔ یکتا: `engine.session-driver`

```json
{
  "id": "engine.session-driver",
  "name": "Session Driver",
  "persian_name": "درایور نشست",
  "number": 32,
  "layer": 2,
  "phase": 410,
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
