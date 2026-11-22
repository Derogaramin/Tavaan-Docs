# 17. خوانای ماشین — سرویس تجارت الکترونیک

> **شناسه:** DOC-SRV-E-COMMERCE-17 · **جزء:** سرویس تجارت الکترونیک (E-commerce Service) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ سرویس تجارت الکترونیک

شناسهٔ یکتا: `service.e-commerce`

```json
{
  "id": "service.e-commerce",
  "name": "E-commerce Service",
  "persian_name": "سرویس تجارت الکترونیک",
  "contract": "ECommerceContract",
  "type": "service",
  "group": "commerce",
  "profile": [
    "shared",
    "full"
  ],
  "depends_on": [
    "persian-payment",
    "repository",
    "orm-core",
    "session",
    "audit"
  ],
  "min_implementations": 2
}
```
