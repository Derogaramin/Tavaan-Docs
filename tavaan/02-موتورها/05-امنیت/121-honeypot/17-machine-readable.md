# 17. خوانای ماشین — تلهٔ عسل

> **شناسه:** DOC-ENG-HONEYPOT-17 · **جزء:** تلهٔ عسل (Honeypot) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ تلهٔ عسل

شناسهٔ یکتا: `engine.honeypot`

```json
{
  "id": "engine.honeypot",
  "name": "Honeypot",
  "persian_name": "تلهٔ عسل",
  "number": 121,
  "layer": 2,
  "phase": 375,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.request"
  ],
  "swappable": false
}
```
