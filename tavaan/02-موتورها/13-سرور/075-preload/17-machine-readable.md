# 17. خوانای ماشین — پیش‌بارگذاری

> **شناسه:** DOC-ENG-PRELOAD-17 · **جزء:** پیش‌بارگذاری (Preload) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ پیش‌بارگذاری

شناسهٔ یکتا: `engine.preload`

```json
{
  "id": "engine.preload",
  "name": "Preload",
  "persian_name": "پیش‌بارگذاری",
  "number": 75,
  "layer": 2,
  "phase": 740,
  "group": "server",
  "profile": [
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.file"
  ],
  "swappable": false
}
```
