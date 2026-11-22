# Agent.md — سرویس کتابخانهٔ رسانه (Media Library Service)

> **شناسه:** DOC-SRV-MEDIA-LIBRARY-AGENT · **جزء:** سرویس کتابخانهٔ رسانه (Media Library Service) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی سرویس کتابخانهٔ رسانه است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** سرویس کتابخانهٔ رسانه (Media Library Service)
- **نوع:** سرویس
- **شناسهٔ مانیفست:** `service.media-library`
- **پیشوند شناسهٔ DOC:** `DOC-SRV-MEDIA-LIBRARY-`
- **قرارداد:** `MediaLibraryContract`
- **گروه:** io · **لایه:**  · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-SRV-MEDIA-LIBRARY-01`, `DOC-SRV-MEDIA-LIBRARY-02`, `DOC-SRV-MEDIA-LIBRARY-03`, `DOC-SRV-MEDIA-LIBRARY-04`, `DOC-SRV-MEDIA-LIBRARY-05`, `DOC-SRV-MEDIA-LIBRARY-06`, `DOC-SRV-MEDIA-LIBRARY-07`, `DOC-SRV-MEDIA-LIBRARY-08`, `DOC-SRV-MEDIA-LIBRARY-09`, `DOC-SRV-MEDIA-LIBRARY-10`, `DOC-SRV-MEDIA-LIBRARY-11`, `DOC-SRV-MEDIA-LIBRARY-12`, `DOC-SRV-MEDIA-LIBRARY-13`, `DOC-SRV-MEDIA-LIBRARY-14`, `DOC-SRV-MEDIA-LIBRARY-15`, `DOC-SRV-MEDIA-LIBRARY-16`, `DOC-SRV-MEDIA-LIBRARY-17`، و `DOC-SRV-MEDIA-LIBRARY-AGENT` (این فایل).

## وابستگی‌ها

Image(11)، Upload(12)، Asset(44)

## استثناهای اختصاصی

`ServiceException` (NotFound/Resolve/Contract/Decorator) و استثناهای دامنهٔ اختصاصی (مثلاً `ContentPublishException`، `CheckoutException`، `MediaVariantException`) که از `DomainException` ارث می‌برند.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد MediaLibraryContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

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

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی سرویس کتابخانهٔ رسانه، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-SRV-MEDIA-LIBRARY-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
