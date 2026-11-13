# 17. خوانای ماشین — منابع

> **شناسه:** DOC-ENG-ASSET-17 · **جزء:** منابع (Asset) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ منابع

شناسهٔ یکتا: `engine.asset`

```json
{
  "id": "engine.asset",
  "name": "Asset",
  "persian_name": "منابع",
  "number": 44,
  "layer": 2,
  "phase": 560,
  "group": "presentation",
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
