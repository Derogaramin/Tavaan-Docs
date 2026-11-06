# Agent.md — پلاگین (Plugin)

> **شناسه:** DOC-PLG-AGENT · **جزء:** پلاگین (Plugin) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی پلاگین است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** پلاگین (Plugin)
- **پیشوند شناسه:** `DOC-PLG-`
- **قرارداد:** `PluginContract` (`install / enable / disable / uninstall / hooks / events / settings / permissions`)
- **لایه:** ۷ (توسعه)

## شناسه‌های جنبه‌ای

`DOC-PLG-01`, `DOC-PLG-02`, `DOC-PLG-03`, `DOC-PLG-04`, `DOC-PLG-05`, `DOC-PLG-06`, `DOC-PLG-07`, `DOC-PLG-08`, `DOC-PLG-09`, `DOC-PLG-10`, `DOC-PLG-11`, `DOC-PLG-12`, `DOC-PLG-13`, `DOC-PLG-14`, `DOC-PLG-15`, `DOC-PLG-16`, `DOC-PLG-17`، و `DOC-PLG-AGENT` (این فایل).

## قواعد کلیدی برای ایجنت

۱. باید بدون ماژول میزبان هم قابل نصب باشد (اما بدون ماژول فعال نیست) و نباید مستقیماً به جداول ماژول میزبان بنویسد.
۲. هر پلاگین باید تست و مستندات درون‌بسته داشته باشد.
۳. مرز: پلاگین بدون وابستگی سخت به ماژول میزبان نصب می‌شود و به جداول میزبان دسترسی مستقیم ندارد.

## نمونه‌ها

Category، Comment، Tag، SEO، Rating، Wishlist، Newsletter، Social Share

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: مانیفست plugin.json ✓، قلاب‌ها ✓، بدون وابستگی سخت ✓، تست با و بدون میزبان ✓، ممیزی امنیتی ✓.

## خلاصهٔ ماشین‌خوان

```yaml
component: plg
name_fa: پلاگین
name_en: Plugin
contract: PluginContract
  type: plugin
  layer: 7
  contract: PluginContract
  lifecycle: ['install', 'enable', 'disable', 'uninstall']
  hooks: True
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی یک پلاگین، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-PLG-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند.
