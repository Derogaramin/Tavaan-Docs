# 17. خوانای ماشین — سرویس مدیریت محتوا

> **شناسه:** DOC-SRV-CONTENT-MANAGEMENT-17 · **جزء:** سرویس مدیریت محتوا (Content Management Service) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ سرویس مدیریت محتوا

شناسهٔ یکتا: `service.content-management`

```json
{
  "id": "service.content-management",
  "name": "Content Management Service",
  "persian_name": "سرویس مدیریت محتوا",
  "contract": "ContentManagementContract",
  "type": "service",
  "group": "content",
  "profile": [
    "shared",
    "full"
  ],
  "depends_on": [
    "view",
    "asset",
    "validator",
    "orm-core",
    "repository"
  ],
  "min_implementations": 2
}
```
