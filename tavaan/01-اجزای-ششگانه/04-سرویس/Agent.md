# Agent.md — سرویس (Service)

> **شناسه:** DOC-SRV-AGENT · **جزء:** سرویس (Service) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی سرویس است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** سرویس (Service)
- **پیشوند شناسه:** `DOC-SRV-`
- **قرارداد:** `ServiceContract` (`گسترش‌دهندهٔ قرارداد دامنه‌ای مشخص (مانند PaymentContract، IdentityContract)`)
- **لایه:** ۵ (سرویس دامنه)

## شناسه‌های جنبه‌ای

`DOC-SRV-01`, `DOC-SRV-02`, `DOC-SRV-03`, `DOC-SRV-04`, `DOC-SRV-05`, `DOC-SRV-06`, `DOC-SRV-07`, `DOC-SRV-08`, `DOC-SRV-09`, `DOC-SRV-10`, `DOC-SRV-11`, `DOC-SRV-12`, `DOC-SRV-13`, `DOC-SRV-14`, `DOC-SRV-15`, `DOC-SRV-16`, `DOC-SRV-17`، و `DOC-SRV-AGENT` (این فایل).

## قواعد کلیدی برای ایجنت

۱. مستقل از ماژول مصرف‌کننده؛ باید حداقل دو پیاده‌سازی جایگزین داشته باشد یا دلیل «تک‌پیاده‌سازی» ثبت شود.
۲. هر سرویس باید تست و مستندات درون‌بسته داشته باشد.
۳. مرز: سرویس مستقل از ماژول مصرف‌کننده است و منطق کاربرد خاص ندارد.

## نمونه‌ها

Identity، PersianDate، Payment، SMS، Notification، Search، Localization، Cache، Storage، Mail، PDF، Media Library

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد دامنه ✓، حداقل دو پیاده‌سازی ✓، تست هر پیاده‌سازی ✓، ممیزی امنیتی برای دادهٔ حساس ✓.

## خلاصهٔ ماشین‌خوان

```yaml
component: srv
name_fa: سرویس
name_en: Service
contract: ServiceContract
  type: service
  layer: 5
  contract: ServiceContract
  swappable: True
  min_implementations: 2
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی یک سرویس، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-SRV-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند.
