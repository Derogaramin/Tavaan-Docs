# 17. خوانای ماشین — رد ممیزی

> **شناسه:** DOC-ENG-AUDIT-TRAIL-17 · **جزء:** رد ممیزی (Audit Trail) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ رد ممیزی

شناسهٔ یکتا: `engine.audit-trail`

```json
{
  "id": "engine.audit-trail",
  "name": "Audit Trail",
  "persian_name": "رد ممیزی",
  "number": 36,
  "layer": 2,
  "phase": 480,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.logger",
    "engine.audit"
  ],
  "swappable": false
}
```
