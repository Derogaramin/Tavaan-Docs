# 17. خوانای ماشین — تولیدکنندهٔ URL

> **شناسه:** DOC-ENG-URL-GENERATOR-17 · **جزء:** تولیدکنندهٔ URL (URL Generator) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ تولیدکنندهٔ URL

شناسهٔ یکتا: `engine.url-generator`

```json
{
  "id": "engine.url-generator",
  "name": "URL Generator",
  "persian_name": "تولیدکنندهٔ URL",
  "number": 101,
  "layer": 2,
  "phase": 535,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.router"
  ],
  "swappable": false
}
```
