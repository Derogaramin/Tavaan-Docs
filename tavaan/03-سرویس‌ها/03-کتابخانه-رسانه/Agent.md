# Agent.md — سرویس کتابخانهٔ رسانه (Media Library Service)

> **شناسه:** DOC-SRV-MEDIA-LIBRARY-AGENT · **جزء:** سرویس کتابخانهٔ رسانه (Media Library Service) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** سرویس کتابخانهٔ رسانه (Media Library Service)
- **نوع:** سرویس
- **شناسهٔ مانیفست:** `service.media-library`
- **پیشوند DOC:** `DOC-SRV-MEDIA-LIBRARY-`
- **قرارداد:** `MediaLibraryContract` (فضاینام `Service\MediaLibraryContract`)
- **گروه/لایه/فاز:** io /  / 
- **پروفایل/بقا:** shared و full / غیرحیاتی

## شناسه‌های جنبه‌ای

`DOC-SRV-MEDIA-LIBRARY-01`, `DOC-SRV-MEDIA-LIBRARY-02`, `DOC-SRV-MEDIA-LIBRARY-03`, `DOC-SRV-MEDIA-LIBRARY-04`, `DOC-SRV-MEDIA-LIBRARY-05`, `DOC-SRV-MEDIA-LIBRARY-06`, `DOC-SRV-MEDIA-LIBRARY-07`, `DOC-SRV-MEDIA-LIBRARY-08`, `DOC-SRV-MEDIA-LIBRARY-09`, `DOC-SRV-MEDIA-LIBRARY-10`, `DOC-SRV-MEDIA-LIBRARY-11`, `DOC-SRV-MEDIA-LIBRARY-12`, `DOC-SRV-MEDIA-LIBRARY-13`, `DOC-SRV-MEDIA-LIBRARY-14`, `DOC-SRV-MEDIA-LIBRARY-15`, `DOC-SRV-MEDIA-LIBRARY-16`, `DOC-SRV-MEDIA-LIBRARY-17`، و `DOC-SRV-MEDIA-LIBRARY-AGENT`.

## وابستگی‌ها

Image(11)، Upload(12)، Asset(44)

## استثناهای اختصاصی

`ServiceException` (NotFound/Resolve/Contract/Decorator) و استثناهای دامنهٔ اختصاصی (مثلاً `ContentPublishException`، `CheckoutException`، `MediaVariantException`) که از `DomainException` ارث می‌برند.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `MediaLibraryContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `service.media-library` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `MediaLibraryContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
