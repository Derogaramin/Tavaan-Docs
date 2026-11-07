# Agent.md — تم (Theme)

> **شناسه:** DOC-THM-AGENT · **جزء:** تم (Theme) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی تم است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** تم (Theme)
- **پیشوند شناسه:** `DOC-THM-`
- **قرارداد:** `ThemeContract` (`render / assets / layout / parent`)
- **لایه:** نمایشی

## شناسه‌های جنبه‌ای

`DOC-THM-01`, `DOC-THM-02`, `DOC-THM-03`, `DOC-THM-04`, `DOC-THM-05`, `DOC-THM-06`, `DOC-THM-07`, `DOC-THM-08`, `DOC-THM-09`, `DOC-THM-10`, `DOC-THM-11`, `DOC-THM-12`, `DOC-THM-13`, `DOC-THM-14`, `DOC-THM-15`, `DOC-THM-16`, `DOC-THM-17`، و `DOC-THM-AGENT` (این فایل).

## قواعد کلیدی برای ایجنت

۱. فقط لایهٔ نمایشی است؛ منطق کسب‌وکار یا دسترسی مستقیم به زیرساخت ممنوع؛ باید RTL پشتیبانی کند.
۲. هر تم باید تست و مستندات درون‌بسته داشته باشد.
۳. مرز: تم فقط لایهٔ نمایشی است و دسترسی مستقیم به زیرساخت یا منطق کسب‌وکار ندارد.

## نمونه‌ها

blog-default، shop-modern، admin-panel، email-template، print-template، lms-modern

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: ThemeContract ✓، RTL ✓، escaping خروجی ✓، assetها ✓، تست رندر ✓.

## خلاصهٔ ماشین‌خوان

```yaml
component: thm
name_fa: تم
name_en: Theme
contract: ThemeContract
  type: theme
  layer: presentation
  contract: ThemeContract
  rtl: True
  inheritance: parent
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی یک تم، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-THM-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند.
