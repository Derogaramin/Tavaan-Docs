# 17. خوانای ماشین — درایور کش فایل

> **شناسه:** DOC-ENG-FILE-CACHE-DRIVER-17 · **جزء:** درایور کش فایل (File Cache Driver) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ درایور کش فایل

شناسهٔ یکتا: `engine.file-cache-driver`

```json
{
  "id": "engine.file-cache-driver",
  "name": "File Cache Driver",
  "persian_name": "درایور کش فایل",
  "number": 63,
  "layer": 1,
  "phase": 610,
  "group": "cache",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.cache",
    "engine.file"
  ],
  "swappable": true
}
```
