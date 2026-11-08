# 17. خوانای ماشین — جریان

> **شناسه:** DOC-ENG-STREAM-17 · **جزء:** جریان (Stream) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ جریان

شناسهٔ یکتا: `engine.stream`

```json
{
  "id": "engine.stream",
  "name": "Stream",
  "persian_name": "جریان",
  "number": 7,
  "layer": 1,
  "phase": 60,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file"
  ],
  "swappable": false
}
```
