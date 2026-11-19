# 17. خوانای ماشین — پست فارسی

> **شناسه:** DOC-ENG-PERSIAN-POST-17 · **جزء:** پست فارسی (Persian Post) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ پست فارسی

شناسهٔ یکتا: `engine.persian-post`

```json
{
  "id": "engine.persian-post",
  "name": "Persian Post",
  "persian_name": "پست فارسی",
  "number": 83,
  "layer": 2,
  "phase": 860,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.http-client"
  ],
  "swappable": false
}
```
