# 17. خوانای ماشین — حذف نرم

> **شناسه:** DOC-ENG-SOFT-DELETE-17 · **جزء:** حذف نرم (Soft Delete) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ حذف نرم

شناسهٔ یکتا: `engine.soft-delete`

```json
{
  "id": "engine.soft-delete",
  "name": "Soft Delete",
  "persian_name": "حذف نرم",
  "number": 111,
  "layer": 2,
  "phase": 330,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.orm-core"
  ],
  "swappable": false
}
```
