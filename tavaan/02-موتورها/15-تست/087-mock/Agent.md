# Agent.md — ماک (Mock)

> **شناسه:** DOC-ENG-MOCK-AGENT · **جزء:** ماک (Mock) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی ماک است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** ماک (Mock)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.mock`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-MOCK-`
- **قرارداد:** `EngineContract`
- **گروه:** testing · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-MOCK-01`, `DOC-ENG-MOCK-02`, `DOC-ENG-MOCK-03`, `DOC-ENG-MOCK-04`, `DOC-ENG-MOCK-05`, `DOC-ENG-MOCK-06`, `DOC-ENG-MOCK-07`, `DOC-ENG-MOCK-08`, `DOC-ENG-MOCK-09`, `DOC-ENG-MOCK-10`, `DOC-ENG-MOCK-11`, `DOC-ENG-MOCK-12`, `DOC-ENG-MOCK-13`, `DOC-ENG-MOCK-14`, `DOC-ENG-MOCK-15`, `DOC-ENG-MOCK-16`, `DOC-ENG-MOCK-17`، و `DOC-ENG-MOCK-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

TestException (Runner/Assertion/Mock/Fixture).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.mock",
  "name": "Mock",
  "persian_name": "ماک",
  "number": 87,
  "layer": 1,
  "phase": 1020,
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

هنگام پیاده‌سازی یا ممیزی ماک، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-MOCK-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
