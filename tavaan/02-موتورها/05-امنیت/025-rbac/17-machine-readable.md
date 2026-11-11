# 17. خوانای ماشین — کنترل دسترسی مبتنی بر نقش

> **شناسه:** DOC-ENG-RBAC-17 · **جزء:** کنترل دسترسی مبتنی بر نقش (RBAC) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ کنترل دسترسی مبتنی بر نقش

شناسهٔ یکتا: `engine.rbac`

```json
{
  "id": "engine.rbac",
  "name": "RBAC",
  "persian_name": "کنترل دسترسی مبتنی بر نقش",
  "number": 25,
  "layer": 2,
  "phase": 340,
  "group": "security",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.auth"
  ],
  "swappable": false
}
```
