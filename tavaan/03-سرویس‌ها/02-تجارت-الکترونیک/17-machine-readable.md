# 17. خوانای ماشین — سرویس تجارت الکترونیک

> **شناسه:** DOC-SRV-E-COMMERCE-17 · **جزء:** سرویس تجارت الکترونیک (E-commerce Service) · **جنبه:** خوانای ماشین
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

مانیفست کامل ساختاریافته و خلاصهٔ خوانای ماشین این سرویس را ارائه می‌دهد.

## شناسهٔ یکتا

`service.e-commerce`

## مانیفست کامل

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

## مدل داده (خلاصه)

| فیلد | مقدار |
|---|---|
| id | `service.e-commerce` |
| name | E-commerce Service |
| persian_name | سرویس تجارت الکترونیک |
| contract | `ECommerceContract` |
| group | `commerce` |
| profile | `shared و full` |
| survival | `non-vital` |

## قواعد مصرف ماشین‌خوان

۱. این مانیفست مرجع یکتای شناسایی جزء است.
۲. وابستگی‌ها از فیلد depends_on حل می‌شوند.
۳. swappable/min_implementations رفتار جایگزینی را تعیین می‌کند.

## هم‌خوانی با لایهٔ Humanized

این مانیفست باید همواره با فایل‌های جنبه‌ای هم‌خوان باشد؛ هر تغییر رفتاری باید در هر دو لایه ثبت شود.
