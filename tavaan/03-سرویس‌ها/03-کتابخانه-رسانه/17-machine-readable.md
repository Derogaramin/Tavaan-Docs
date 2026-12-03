# 17. خوانای ماشین — سرویس کتابخانهٔ رسانه

> **شناسه:** DOC-SRV-MEDIA-LIBRARY-17 · **جزء:** سرویس کتابخانهٔ رسانه (Media Library Service) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این سرویس را ارائه می‌دهد.

## شناسهٔ یکتا

`service.media-library`

## مانیفست کامل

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

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `service.media-library` |
| name | Media Library Service |
| persian_name | سرویس کتابخانهٔ رسانه |
| contract | `MediaLibraryContract` |
| group | `io` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
