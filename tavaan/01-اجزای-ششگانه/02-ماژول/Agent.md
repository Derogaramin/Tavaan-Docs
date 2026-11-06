# Agent.md — ماژول (Module)

> **شناسه:** DOC-MOD-AGENT · **جزء:** ماژول (Module) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی ماژول است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** ماژول (Module)
- **پیشوند شناسه:** `DOC-MOD-`
- **قرارداد:** `ModuleContract` (`install / enable / disable / uninstall / migrate / rollback / routes / services / events / permissions`)
- **لایه:** ۶ (کاربرد)

## شناسه‌های جنبه‌ای

`DOC-MOD-01`, `DOC-MOD-02`, `DOC-MOD-03`, `DOC-MOD-04`, `DOC-MOD-05`, `DOC-MOD-06`, `DOC-MOD-07`, `DOC-MOD-08`, `DOC-MOD-09`, `DOC-MOD-10`, `DOC-MOD-11`, `DOC-MOD-12`, `DOC-MOD-13`, `DOC-MOD-14`, `DOC-MOD-15`, `DOC-MOD-16`, `DOC-MOD-17`، و `DOC-MOD-AGENT` (این فایل).

## قواعد کلیدی برای ایجنت

۱. مالک جریان اصلی کاربرد، مسیرها، کنترلرها، سرویس‌های دامنه و تنظیمات خود است.
۲. هر ماژول باید تست و مستندات درون‌بسته داشته باشد.
۳. مرز: ماژول به ماژول دیگر کوپل نمی‌شود و وابستگی فقط از طریق سرویس و قرارداد دامنه برقرار می‌شود.

## نمونه‌ها

Blog، Shop، CMS، Forum، CRM، Portfolio، News، LMS

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد ✓، migration و rollback ✓، مسیرها ✓، نقش‌ها و اجازه‌ها ✓، رویدادهای دامنه ✓، تست feature ✓، مستندات ✓.

## خلاصهٔ ماشین‌خوان

```yaml
component: mod
name_fa: ماژول
name_en: Module
contract: ModuleContract
  type: module
  layer: 6
  contract: ModuleContract
  lifecycle: ['install', 'enable', 'disable', 'uninstall']
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی یک ماژول، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-MOD-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند.
