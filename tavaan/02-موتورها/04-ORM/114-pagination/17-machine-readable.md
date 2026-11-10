# 17. خوانای ماشین — صفحه‌بندی

> **شناسه:** DOC-ENG-PAGINATION-17 · **جزء:** صفحه‌بندی (Pagination) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ صفحه‌بندی

شناسهٔ یکتا: `engine.pagination`

```json
{
  "id": "engine.pagination",
  "name": "Pagination",
  "persian_name": "صفحه‌بندی",
  "number": 114,
  "layer": 2,
  "phase": 360,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.query-builder"
  ],
  "swappable": false
}
```
