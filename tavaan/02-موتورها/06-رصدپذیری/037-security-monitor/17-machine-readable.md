# 17. خوانای ماشین — پایش امنیت

> **شناسه:** DOC-ENG-SECURITY-MONITOR-17 · **جزء:** پایش امنیت (Security Monitor) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ پایش امنیت

شناسهٔ یکتا: `engine.security-monitor`

```json
{
  "id": "engine.security-monitor",
  "name": "Security Monitor",
  "persian_name": "پایش امنیت",
  "number": 37,
  "layer": 2,
  "phase": 490,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.config"
  ],
  "swappable": false
}
```
