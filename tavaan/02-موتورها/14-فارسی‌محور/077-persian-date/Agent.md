# Agent.md — تقویم جلالی (Persian Date)

> **شناسه:** DOC-ENG-PERSIAN-DATE-AGENT · **جزء:** تقویم جلالی (Persian Date) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی تقویم جلالی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** تقویم جلالی (Persian Date)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.persian-date`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-PERSIAN-DATE-`
- **قرارداد:** `EngineContract`
- **گروه:** persian-first · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-PERSIAN-DATE-01`, `DOC-ENG-PERSIAN-DATE-02`, `DOC-ENG-PERSIAN-DATE-03`, `DOC-ENG-PERSIAN-DATE-04`, `DOC-ENG-PERSIAN-DATE-05`, `DOC-ENG-PERSIAN-DATE-06`, `DOC-ENG-PERSIAN-DATE-07`, `DOC-ENG-PERSIAN-DATE-08`, `DOC-ENG-PERSIAN-DATE-09`, `DOC-ENG-PERSIAN-DATE-10`, `DOC-ENG-PERSIAN-DATE-11`, `DOC-ENG-PERSIAN-DATE-12`, `DOC-ENG-PERSIAN-DATE-13`, `DOC-ENG-PERSIAN-DATE-14`, `DOC-ENG-PERSIAN-DATE-15`, `DOC-ENG-PERSIAN-DATE-16`, `DOC-ENG-PERSIAN-DATE-17`، و `DOC-ENG-PERSIAN-DATE-AGENT` (این فایل).

## وابستگی‌ها

موتور 119 — Clock (ساعت)

## استثناهای اختصاصی

PersianFirstException (Date/Number/Payment/Sms/Post/Validation).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.persian-date",
  "name": "Persian Date",
  "persian_name": "تقویم جلالی",
  "number": 77,
  "layer": 1,
  "phase": 800,
  "group": "persian-first",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.clock"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی تقویم جلالی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-PERSIAN-DATE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
