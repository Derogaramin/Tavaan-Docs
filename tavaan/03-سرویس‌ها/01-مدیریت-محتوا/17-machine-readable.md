# 17. خوانای ماشین — سرویس مدیریت محتوا

> **شناسه:** DOC-SRV-CONTENT-MANAGEMENT-17 · **جزء:** سرویس مدیریت محتوا (Content Management Service) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این سرویس را ارائه می‌دهد.

## شناسهٔ یکتا

`service.content-management`

## مانیفست کامل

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

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `service.content-management` |
| name | Content Management Service |
| persian_name | سرویس مدیریت محتوا |
| contract | `ContentManagementContract` |
| group | `content` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
