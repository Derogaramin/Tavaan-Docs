# 17. خوانای ماشین — پیام‌های یک‌بارمصرف

> **شناسه:** DOC-ENG-FLASH-MESSAGES-17 · **جزء:** پیام‌های یک‌بارمصرف (Flash Messages) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ پیام‌های یک‌بارمصرف

شناسهٔ یکتا: `engine.flash-messages`

```json
{
  "id": "engine.flash-messages",
  "name": "Flash Messages",
  "persian_name": "پیام‌های یک‌بارمصرف",
  "number": 104,
  "layer": 2,
  "phase": 570,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.session",
    "engine.view"
  ],
  "swappable": false
}
```
