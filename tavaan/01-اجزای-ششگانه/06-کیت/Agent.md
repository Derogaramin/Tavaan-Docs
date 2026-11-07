# Agent.md — کیت (Kit)

> **شناسه:** DOC-KIT-AGENT · **جزء:** کیت (Kit) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی کیت است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** کیت (Kit)
- **پیشوند شناسه:** `DOC-KIT-`
- **قرارداد:** `KitContract` (`install / enable / disable / uninstall / dependencies / activation_order`)
- **لایه:** ۸ (ترکیب‌بندی)

## شناسه‌های جنبه‌ای

`DOC-KIT-01`, `DOC-KIT-02`, `DOC-KIT-03`, `DOC-KIT-04`, `DOC-KIT-05`, `DOC-KIT-06`, `DOC-KIT-07`, `DOC-KIT-08`, `DOC-KIT-09`, `DOC-KIT-10`, `DOC-KIT-11`, `DOC-KIT-12`, `DOC-KIT-13`, `DOC-KIT-14`, `DOC-KIT-15`, `DOC-KIT-16`, `DOC-KIT-17`، و `DOC-KIT-AGENT` (این فایل).

## قواعد کلیدی برای ایجنت

۱. کد تکراری تولید نمی‌کند؛ ترکیب‌بندی، وابستگی‌ها و ترتیب فعال‌سازی را تعریف می‌کند.
۲. هر کیت باید تست و مستندات درون‌بسته داشته باشد.
۳. مرز: کیت فقط ترکیب‌بندی است و کد جدید تولید نمی‌کند.

## نمونه‌ها

shop-kit، blog-kit، corporate-kit، startup-kit، news-kit، lms-kit، health-kit

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: مانیفست کیت ✓، ترتیب فعال‌سازی ✓، وابستگی‌ها ✓، تست یکپارچه ✓، ممیزی اجزا ✓.

## خلاصهٔ ماشین‌خوان

```yaml
component: kit
name_fa: کیت
name_en: Kit
contract: KitContract
  type: kit
  layer: 8
  contract: KitContract
  composition: True
  activation_order: True
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی یک کیت، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-KIT-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند.
