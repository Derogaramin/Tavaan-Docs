# 17. خوانای ماشین — آپلود

> **شناسه:** DOC-ENG-UPLOAD-17 · **جزء:** آپلود (Upload) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ آپلود

شناسهٔ یکتا: `engine.upload`

```json
{
  "id": "engine.upload",
  "name": "Upload",
  "persian_name": "آپلود",
  "number": 12,
  "layer": 2,
  "phase": 110,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file",
    "engine.image"
  ],
  "swappable": false
}
```
