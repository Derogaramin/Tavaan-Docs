# Agent.md — فیچر (Fixture)

> **شناسه:** DOC-ENG-FIXTURE-AGENT · **جزء:** فیچر (Fixture) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی فیچر است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** فیچر (Fixture)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.fixture`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-FIXTURE-`
- **قرارداد:** `EngineContract`
- **گروه:** testing · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-FIXTURE-01`, `DOC-ENG-FIXTURE-02`, `DOC-ENG-FIXTURE-03`, `DOC-ENG-FIXTURE-04`, `DOC-ENG-FIXTURE-05`, `DOC-ENG-FIXTURE-06`, `DOC-ENG-FIXTURE-07`, `DOC-ENG-FIXTURE-08`, `DOC-ENG-FIXTURE-09`, `DOC-ENG-FIXTURE-10`, `DOC-ENG-FIXTURE-11`, `DOC-ENG-FIXTURE-12`, `DOC-ENG-FIXTURE-13`, `DOC-ENG-FIXTURE-14`, `DOC-ENG-FIXTURE-15`, `DOC-ENG-FIXTURE-16`, `DOC-ENG-FIXTURE-17`، و `DOC-ENG-FIXTURE-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

TestException (Runner/Assertion/Mock/Fixture).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.fixture",
  "name": "Fixture",
  "persian_name": "فیچر",
  "number": 88,
  "layer": 1,
  "phase": 1030,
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

هنگام پیاده‌سازی یا ممیزی فیچر، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-FIXTURE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
