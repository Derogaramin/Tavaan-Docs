# 17. خوانای ماشین — سرویس کتابخانهٔ رسانه

> **شناسه:** DOC-SRV-MEDIA-LIBRARY-17 · **جزء:** سرویس کتابخانهٔ رسانه (Media Library Service) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، خلاصهٔ ساختاریافتهٔ خوانا برای ماشین از جزء ارائه می‌کند. این خلاصه توسط ایجنت‌ها و ابزارهای ممیزی مصرف می‌شود و باید با سایر جنبه‌ها همسو باشد.

## مانیفست ساختاریافتهٔ سرویس کتابخانهٔ رسانه

شناسهٔ یکتا: `service.media-library`

```json
{
  "id": "service.media-library",
  "name": "Media Library Service",
  "persian_name": "سرویس کتابخانهٔ رسانه",
  "contract": "MediaLibraryContract",
  "type": "service",
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "depends_on": [
    "image",
    "upload",
    "asset"
  ],
  "min_implementations": 2
}
```
