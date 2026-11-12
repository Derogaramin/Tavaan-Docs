# 17. خوانای ماشین — ممیزی

> **شناسه:** DOC-ENG-AUDIT-17 · **جزء:** ممیزی (Audit) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ ممیزی

شناسهٔ یکتا: `engine.audit`

```json
{
  "id": "engine.audit",
  "name": "Audit",
  "persian_name": "ممیزی",
  "number": 30,
  "layer": 2,
  "phase": 390,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.logger"
  ],
  "swappable": false
}
```
