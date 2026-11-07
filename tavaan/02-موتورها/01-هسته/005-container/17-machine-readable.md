# 17. خوانای ماشین — کانتینر

> **شناسه:** DOC-ENG-CONTAINER-17 · **جزء:** کانتینر (Container) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ کانتینر

شناسهٔ یکتا: `engine.container`

```json
{
  "id": "engine.container",
  "name": "Container",
  "persian_name": "کانتینر",
  "number": 5,
  "layer": 0,
  "phase": 40,
  "group": "kernel",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.config"
  ],
  "swappable": false
}
```
