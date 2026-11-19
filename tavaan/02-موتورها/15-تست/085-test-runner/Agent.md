# Agent.md — اجراکنندهٔ تست (Test Runner)

> **شناسه:** DOC-ENG-TEST-RUNNER-AGENT · **جزء:** اجراکنندهٔ تست (Test Runner) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی اجراکنندهٔ تست است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** اجراکنندهٔ تست (Test Runner)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.test-runner`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-TEST-RUNNER-`
- **قرارداد:** `EngineContract`
- **گروه:** testing · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-TEST-RUNNER-01`, `DOC-ENG-TEST-RUNNER-02`, `DOC-ENG-TEST-RUNNER-03`, `DOC-ENG-TEST-RUNNER-04`, `DOC-ENG-TEST-RUNNER-05`, `DOC-ENG-TEST-RUNNER-06`, `DOC-ENG-TEST-RUNNER-07`, `DOC-ENG-TEST-RUNNER-08`, `DOC-ENG-TEST-RUNNER-09`, `DOC-ENG-TEST-RUNNER-10`, `DOC-ENG-TEST-RUNNER-11`, `DOC-ENG-TEST-RUNNER-12`, `DOC-ENG-TEST-RUNNER-13`, `DOC-ENG-TEST-RUNNER-14`, `DOC-ENG-TEST-RUNNER-15`, `DOC-ENG-TEST-RUNNER-16`, `DOC-ENG-TEST-RUNNER-17`، و `DOC-ENG-TEST-RUNNER-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

TestException (Runner/Assertion/Mock/Fixture).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.test-runner",
  "name": "Test Runner",
  "persian_name": "اجراکنندهٔ تست",
  "number": 85,
  "layer": 1,
  "phase": 1000,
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

هنگام پیاده‌سازی یا ممیزی اجراکنندهٔ تست، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-TEST-RUNNER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
