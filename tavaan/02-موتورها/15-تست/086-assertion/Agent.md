# Agent.md — ادعا (Assertion)

> **شناسه:** DOC-ENG-ASSERTION-AGENT · **جزء:** ادعا (Assertion) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی ادعا است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** ادعا (Assertion)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.assertion`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-ASSERTION-`
- **قرارداد:** `EngineContract`
- **گروه:** testing · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-ASSERTION-01`, `DOC-ENG-ASSERTION-02`, `DOC-ENG-ASSERTION-03`, `DOC-ENG-ASSERTION-04`, `DOC-ENG-ASSERTION-05`, `DOC-ENG-ASSERTION-06`, `DOC-ENG-ASSERTION-07`, `DOC-ENG-ASSERTION-08`, `DOC-ENG-ASSERTION-09`, `DOC-ENG-ASSERTION-10`, `DOC-ENG-ASSERTION-11`, `DOC-ENG-ASSERTION-12`, `DOC-ENG-ASSERTION-13`, `DOC-ENG-ASSERTION-14`, `DOC-ENG-ASSERTION-15`, `DOC-ENG-ASSERTION-16`, `DOC-ENG-ASSERTION-17`، و `DOC-ENG-ASSERTION-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

TestException (Runner/Assertion/Mock/Fixture).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.assertion",
  "name": "Assertion",
  "persian_name": "ادعا",
  "number": 86,
  "layer": 0,
  "phase": 1010,
  "group": "testing",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی ادعا، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-ASSERTION-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
