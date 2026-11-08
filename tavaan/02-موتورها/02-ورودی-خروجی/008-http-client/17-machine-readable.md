# 17. خوانای ماشین — کلاینت HTTP

> **شناسه:** DOC-ENG-HTTP-CLIENT-17 · **جزء:** کلاینت HTTP (Http Client) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ کلاینت HTTP

شناسهٔ یکتا: `engine.http-client`

```json
{
  "id": "engine.http-client",
  "name": "Http Client",
  "persian_name": "کلاینت HTTP",
  "number": 8,
  "layer": 2,
  "phase": 70,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.stream"
  ],
  "swappable": false
}
```
