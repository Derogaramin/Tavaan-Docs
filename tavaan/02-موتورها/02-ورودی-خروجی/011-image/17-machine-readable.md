# 17. خوانای ماشین — تصویر

> **شناسه:** DOC-ENG-IMAGE-17 · **جزء:** تصویر (Image) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ تصویر

شناسهٔ یکتا: `engine.image`

```json
{
  "id": "engine.image",
  "name": "Image",
  "persian_name": "تصویر",
  "number": 11,
  "layer": 2,
  "phase": 100,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.file"
  ],
  "swappable": false
}
```
