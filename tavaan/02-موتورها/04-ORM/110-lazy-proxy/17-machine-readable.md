# 17. خوانای ماشین — پراکسی تنبل

> **شناسه:** DOC-ENG-LAZY-PROXY-17 · **جزء:** پراکسی تنبل (Lazy Proxy) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ پراکسی تنبل

شناسهٔ یکتا: `engine.lazy-proxy`

```json
{
  "id": "engine.lazy-proxy",
  "name": "Lazy Proxy",
  "persian_name": "پراکسی تنبل",
  "number": 110,
  "layer": 2,
  "phase": 320,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.relationship-manager"
  ],
  "swappable": false
}
```
