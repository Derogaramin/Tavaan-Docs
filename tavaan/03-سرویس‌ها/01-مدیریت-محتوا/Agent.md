# Agent.md — سرویس مدیریت محتوا (Content Management Service)

> **شناسه:** DOC-SRV-CONTENT-MANAGEMENT-AGENT · **جزء:** سرویس مدیریت محتوا (Content Management Service) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** سرویس مدیریت محتوا (Content Management Service)
- **نوع:** سرویس
- **شناسهٔ مانیفست:** `service.content-management`
- **پیشوند DOC:** `DOC-SRV-CONTENT-MANAGEMENT-`
- **قرارداد:** `ContentManagementContract` (فضاینام `Service\ContentManagementContract`)
- **گروه/لایه/فاز:** content /  / 
- **پروفایل/بقا:** shared و full / غیرحیاتی

## شناسه‌های جنبه‌ای

`DOC-SRV-CONTENT-MANAGEMENT-01`, `DOC-SRV-CONTENT-MANAGEMENT-02`, `DOC-SRV-CONTENT-MANAGEMENT-03`, `DOC-SRV-CONTENT-MANAGEMENT-04`, `DOC-SRV-CONTENT-MANAGEMENT-05`, `DOC-SRV-CONTENT-MANAGEMENT-06`, `DOC-SRV-CONTENT-MANAGEMENT-07`, `DOC-SRV-CONTENT-MANAGEMENT-08`, `DOC-SRV-CONTENT-MANAGEMENT-09`, `DOC-SRV-CONTENT-MANAGEMENT-10`, `DOC-SRV-CONTENT-MANAGEMENT-11`, `DOC-SRV-CONTENT-MANAGEMENT-12`, `DOC-SRV-CONTENT-MANAGEMENT-13`, `DOC-SRV-CONTENT-MANAGEMENT-14`, `DOC-SRV-CONTENT-MANAGEMENT-15`, `DOC-SRV-CONTENT-MANAGEMENT-16`, `DOC-SRV-CONTENT-MANAGEMENT-17`، و `DOC-SRV-CONTENT-MANAGEMENT-AGENT`.

## وابستگی‌ها

View(42)، Asset(44)، Validator(117)، ORM Core(105)، Repository(18)

## استثناهای اختصاصی

`ServiceException` (NotFound/Resolve/Contract/Decorator) و استثناهای دامنهٔ اختصاصی (مثلاً `ContentPublishException`، `CheckoutException`، `MediaVariantException`) که از `DomainException` ارث می‌برند.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `ContentManagementContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `service.content-management` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `ContentManagementContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
