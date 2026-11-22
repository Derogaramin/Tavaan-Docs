# Agent.md — سرویس تجارت الکترونیک (E-commerce Service)

> **شناسه:** DOC-SRV-E-COMMERCE-AGENT · **جزء:** سرویس تجارت الکترونیک (E-commerce Service) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی سرویس تجارت الکترونیک است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** سرویس تجارت الکترونیک (E-commerce Service)
- **نوع:** سرویس
- **شناسهٔ مانیفست:** `service.e-commerce`
- **پیشوند شناسهٔ DOC:** `DOC-SRV-E-COMMERCE-`
- **قرارداد:** `ECommerceContract`
- **گروه:** commerce · **لایه:**  · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-SRV-E-COMMERCE-01`, `DOC-SRV-E-COMMERCE-02`, `DOC-SRV-E-COMMERCE-03`, `DOC-SRV-E-COMMERCE-04`, `DOC-SRV-E-COMMERCE-05`, `DOC-SRV-E-COMMERCE-06`, `DOC-SRV-E-COMMERCE-07`, `DOC-SRV-E-COMMERCE-08`, `DOC-SRV-E-COMMERCE-09`, `DOC-SRV-E-COMMERCE-10`, `DOC-SRV-E-COMMERCE-11`, `DOC-SRV-E-COMMERCE-12`, `DOC-SRV-E-COMMERCE-13`, `DOC-SRV-E-COMMERCE-14`, `DOC-SRV-E-COMMERCE-15`, `DOC-SRV-E-COMMERCE-16`, `DOC-SRV-E-COMMERCE-17`، و `DOC-SRV-E-COMMERCE-AGENT` (این فایل).

## وابستگی‌ها

Persian Payment(81)، Repository(18)، ORM Core(105)، Session(31)، Audit(30)

## استثناهای اختصاصی

`ServiceException` (NotFound/Resolve/Contract/Decorator) و استثناهای دامنهٔ اختصاصی (مثلاً `ContentPublishException`، `CheckoutException`، `MediaVariantException`) که از `DomainException` ارث می‌برند.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد ECommerceContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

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

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی سرویس تجارت الکترونیک، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-SRV-E-COMMERCE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
