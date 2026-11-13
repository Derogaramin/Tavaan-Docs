# 17. خوانای ماشین — نما

> **شناسه:** DOC-ENG-VIEW-17 · **جزء:** نما (View) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ نما

شناسهٔ یکتا: `engine.view`

```json
{
  "id": "engine.view",
  "name": "View",
  "persian_name": "نما",
  "number": 42,
  "layer": 2,
  "phase": 540,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.template-compiler"
  ],
  "swappable": false
}
```
