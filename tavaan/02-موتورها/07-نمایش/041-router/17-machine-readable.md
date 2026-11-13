# 17. خوانای ماشین — مسیریاب

> **شناسه:** DOC-ENG-ROUTER-17 · **جزء:** مسیریاب (Router) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ مسیریاب

شناسهٔ یکتا: `engine.router`

```json
{
  "id": "engine.router",
  "name": "Router",
  "persian_name": "مسیریاب",
  "number": 41,
  "layer": 2,
  "phase": 530,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.request"
  ],
  "swappable": false
}
```
