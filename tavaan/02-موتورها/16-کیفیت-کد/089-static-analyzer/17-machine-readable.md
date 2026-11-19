# 17. خوانای ماشین — تحلیل‌گر ایستا

> **شناسه:** DOC-ENG-STATIC-ANALYZER-17 · **جزء:** تحلیل‌گر ایستا (Static Analyzer) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ تحلیل‌گر ایستا

شناسهٔ یکتا: `engine.static-analyzer`

```json
{
  "id": "engine.static-analyzer",
  "name": "Static Analyzer",
  "persian_name": "تحلیل‌گر ایستا",
  "number": 89,
  "layer": 2,
  "phase": 1040,
  "group": "code-quality",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [],
  "swappable": false
}
```
