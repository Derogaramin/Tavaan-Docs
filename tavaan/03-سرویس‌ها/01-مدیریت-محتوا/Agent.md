# Agent.md — سرویس مدیریت محتوا (Content Management Service)

> **شناسه:** DOC-SRV-CONTENT-MANAGEMENT-AGENT · **جزء:** سرویس مدیریت محتوا (Content Management Service) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی سرویس مدیریت محتوا است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** سرویس مدیریت محتوا (Content Management Service)
- **نوع:** سرویس
- **شناسهٔ مانیفست:** `service.content-management`
- **پیشوند شناسهٔ DOC:** `DOC-SRV-CONTENT-MANAGEMENT-`
- **قرارداد:** `ContentManagementContract`
- **گروه:** content · **لایه:**  · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-SRV-CONTENT-MANAGEMENT-01`, `DOC-SRV-CONTENT-MANAGEMENT-02`, `DOC-SRV-CONTENT-MANAGEMENT-03`, `DOC-SRV-CONTENT-MANAGEMENT-04`, `DOC-SRV-CONTENT-MANAGEMENT-05`, `DOC-SRV-CONTENT-MANAGEMENT-06`, `DOC-SRV-CONTENT-MANAGEMENT-07`, `DOC-SRV-CONTENT-MANAGEMENT-08`, `DOC-SRV-CONTENT-MANAGEMENT-09`, `DOC-SRV-CONTENT-MANAGEMENT-10`, `DOC-SRV-CONTENT-MANAGEMENT-11`, `DOC-SRV-CONTENT-MANAGEMENT-12`, `DOC-SRV-CONTENT-MANAGEMENT-13`, `DOC-SRV-CONTENT-MANAGEMENT-14`, `DOC-SRV-CONTENT-MANAGEMENT-15`, `DOC-SRV-CONTENT-MANAGEMENT-16`, `DOC-SRV-CONTENT-MANAGEMENT-17`، و `DOC-SRV-CONTENT-MANAGEMENT-AGENT` (این فایل).

## وابستگی‌ها

View(42)، Asset(44)، Validator(117)، ORM Core(105)، Repository(18)

## استثناهای اختصاصی

`ServiceException` (NotFound/Resolve/Contract/Decorator) و استثناهای دامنهٔ اختصاصی (مثلاً `ContentPublishException`، `CheckoutException`، `MediaVariantException`) که از `DomainException` ارث می‌برند.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد ContentManagementContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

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

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی سرویس مدیریت محتوا، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-SRV-CONTENT-MANAGEMENT-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
