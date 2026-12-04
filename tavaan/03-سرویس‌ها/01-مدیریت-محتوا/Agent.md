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


---


<!-- A5-DEEPEN -->

---
## شناسایی کامل

این بلوک منبع حقیقت ایجنت برای تصمیم‌گیری خودکار است؛ هر ابزار خودکارسازی باید از همین مقدارها بخواند.

| ویژگی | مقدار |
|---|---|
| نام فارسی | `سرویس مدیریت محتوا` |
| نام لاتین | `سرویس مدیریت محتوا (Content Management Service)` |
| نوع | `جزء` |
| شناسهٔ مانیفست | `service.content-management` |
| پیشوند DOC | `DOC-SRV-CONTENT-MANAGEMENT-` |
| قرارداد رسمی | `ContentManagementContract` |
| گروه | `content` |
| لایه | `—` |
| فاز | `—` |
| پروفایل | `shared، full` |
| بقا | `non-vital` (`غیرحیاتی`) |
| قابل جابجایی | `—` |
| وابستگی‌ها | `view`، `asset`، `validator`، `orm-core`، `repository` |
## مرز تصمیم‌گیری ایجنت

ایجنت فقط در محدودهٔ زیر تصمیم می‌گیرد؛ هر تصمیم خارج از این مرز نامعتبر است و باید ابتدا مستند تکمیل شود.

۱. انتخاب نام متد و ثابت: فقط از قرارداد رسمی، نه اختراع نام.
۲. ترتیب بوت و تراکنش: فقط طبق مانیفست و جنبهٔ ۰۳.
۳. مدیریت خطا: فقط طبق جنبهٔ ۱۱؛ هیچ خطای خاموش مجاز نیست.
۴. پیکربندی: فقط کلیدهای جنبهٔ ۰۶؛ افزودن کلید نیازمند مستندسازی است.
۵. اعتبارسنجی ورودی: همیشه پیش از ورود به منطق اصلی.
۶. تست: پوشش ≥ ۹۰٪ با مجموعهٔ تست در جنبهٔ ۱۲.
## خطاهای رایج ایجنت

این فهرست بر اساس تجربهٔ بازبینی کد تهیه شده و ایجنت باید پیش از ادغام آن‌ها را بررسی کند.

۱. اختراع متد خارج از قرارداد و فراخوانی آن در لایهٔ بالاتر.
۲. استفاده از `new` برای وابستگی به‌جای تزریق از کانتینر.
۳. ذخیرهٔ state در `static` mutable.
۴. پرتاب `\Exception` عمومی به‌جای استثنای اختصاصی جنبهٔ ۱۱.
۵. فرض کردن پروفایل فعال بدون بررسی مانیفست.
۶. نادیده گرفتن `declare(strict_types=1);` در فایل جدید.
۷. اضافه کردن وابستگی Composer خارجی بدون ADR.
۸. نگارش تست وابسته به زمان/شبکه واقعی به‌جای double.
## رفتار انتظری از ایجنت (گسترده)

این فهرست رفتار انتظری را با جزئیات تکمیل می‌کند.

۱. ابتدا README و سپس Agent.md (همین فایل) را بخواند.
۲. مانیفست JSON را به‌عنوان منبع حقیقت بپذیرد.
۳. قرارداد رسمی را با امضای دقیق و `declare(strict_types=1);` پیاده کند.
۴. رفتار را دقیقاً طبق جنبهٔ ۰۵ پیاده کند؛ تفسیر شخصی مجاز نیست.
۵. پیکربندی را فقط از کلیدهای جنبهٔ ۰۶ بخواند.
۶. خطاها را طبق جنبهٔ ۱۱ پرتاب و مهار کند.
۷. امنیت را طبق جنبهٔ ۰۹ و مدل STRIDE اعمال کند.
۸. تست‌ها را طبق جنبهٔ ۱۲ با پوشش ≥ ۹۰٪ بنویسد.
۹. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۱۰. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
۱۱. در صورت تعارض متن‌ها، اولویت با جنبهٔ تخصصی است.
## چک‌لیست پیش از ادغام

- [ ] قرارداد `ContentManagementContract` پیاده و تست شده.
- [ ] مانیفست `service.content-management` معتبر است.
- [ ] چرخهٔ عمر register/boot/shutdown کامل است.
- [ ] بقای `non-vital` طبق ADR-014 پیاده شده.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] هیچ وابستگی خارجی اضافه نشده.
- [ ] تمام فایل‌ها strict_types دارند.
- [ ] هیچ state سراسری mutable نیست.
- [ ] چک‌لیست جنبهٔ ۱۴ تأیید شده.
- [ ] این پوشه مستقل و قابل‌استخراج است.
