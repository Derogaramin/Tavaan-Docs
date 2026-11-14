# 17. خوانای ماشین — آهنگر ویو

> **شناسه:** DOC-ENG-VIEW-COMPOSER-17 · **جزء:** آهنگر ویو (View Composer) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ آهنگر ویو

شناسهٔ یکتا: `engine.view-composer`

```json
{
  "id": "engine.view-composer",
  "name": "View Composer",
  "persian_name": "آهنگر ویو",
  "number": 102,
  "layer": 2,
  "phase": 545,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.view"
  ],
  "swappable": false
}
```
