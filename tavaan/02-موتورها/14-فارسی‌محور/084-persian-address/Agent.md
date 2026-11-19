# Agent.md — آدرس فارسی (Persian Address)

> **شناسه:** DOC-ENG-PERSIAN-ADDRESS-AGENT · **جزء:** آدرس فارسی (Persian Address) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی آدرس فارسی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** آدرس فارسی (Persian Address)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-address`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-PERSIAN-ADDRESS-`
- **قرارداد:** `EngineContract`
- **گروه:** persian-first · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-ADDRESS-01`, `DOC-ENG-PERSIAN-ADDRESS-02`, `DOC-ENG-PERSIAN-ADDRESS-03`, `DOC-ENG-PERSIAN-ADDRESS-04`, `DOC-ENG-PERSIAN-ADDRESS-05`, `DOC-ENG-PERSIAN-ADDRESS-06`, `DOC-ENG-PERSIAN-ADDRESS-07`, `DOC-ENG-PERSIAN-ADDRESS-08`, `DOC-ENG-PERSIAN-ADDRESS-09`, `DOC-ENG-PERSIAN-ADDRESS-10`, `DOC-ENG-PERSIAN-ADDRESS-11`, `DOC-ENG-PERSIAN-ADDRESS-12`, `DOC-ENG-PERSIAN-ADDRESS-13`, `DOC-ENG-PERSIAN-ADDRESS-14`, `DOC-ENG-PERSIAN-ADDRESS-15`, `DOC-ENG-PERSIAN-ADDRESS-16`, `DOC-ENG-PERSIAN-ADDRESS-17`، و `DOC-ENG-PERSIAN-ADDRESS-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.persian-address",
  "name": "Persian Address",
  "persian_name": "آدرس فارسی",
  "number": 84,
  "layer": 1,
  "phase": 870,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی آدرس فارسی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-PERSIAN-ADDRESS-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
