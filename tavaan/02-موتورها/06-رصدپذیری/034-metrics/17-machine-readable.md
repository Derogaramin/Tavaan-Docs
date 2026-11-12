# 17. خوانای ماشین — معیارها

> **شناسه:** DOC-ENG-METRICS-17 · **جزء:** معیارها (Metrics) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ معیارها

شناسهٔ یکتا: `engine.metrics`

```json
{
  "id": "engine.metrics",
  "name": "Metrics",
  "persian_name": "معیارها",
  "number": 34,
  "layer": 2,
  "phase": 460,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.cache"
  ],
  "swappable": false
}
```
