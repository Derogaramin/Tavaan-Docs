# 17. خوانای ماشین — پورت سرور

> **شناسه:** DOC-ENG-SERVER-PORT-17 · **جزء:** پورت سرور (Server Port) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ پورت سرور

شناسهٔ یکتا: `engine.server-port`

```json
{
  "id": "engine.server-port",
  "name": "Server Port",
  "persian_name": "پورت سرور",
  "number": 74,
  "layer": 2,
  "phase": 730,
  "group": "server",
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
