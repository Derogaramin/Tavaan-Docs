# 17. خوانای ماشین — ردیاب

> **شناسه:** DOC-ENG-TRACER-17 · **جزء:** ردیاب (Tracer) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ ردیاب

شناسهٔ یکتا: `engine.tracer`

```json
{
  "id": "engine.tracer",
  "name": "Tracer",
  "persian_name": "ردیاب",
  "number": 35,
  "layer": 2,
  "phase": 470,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.logger"
  ],
  "swappable": false
}
```
