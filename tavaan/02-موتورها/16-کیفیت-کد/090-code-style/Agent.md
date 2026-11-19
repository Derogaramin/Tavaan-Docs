# Agent.md — سبک کد (Code Style)

> **شناسه:** DOC-ENG-CODE-STYLE-AGENT · **جزء:** سبک کد (Code Style) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی سبک کد است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** سبک کد (Code Style)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.code-style`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-CODE-STYLE-`
- **قرارداد:** `EngineContract`
- **گروه:** code-quality · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-CODE-STYLE-01`, `DOC-ENG-CODE-STYLE-02`, `DOC-ENG-CODE-STYLE-03`, `DOC-ENG-CODE-STYLE-04`, `DOC-ENG-CODE-STYLE-05`, `DOC-ENG-CODE-STYLE-06`, `DOC-ENG-CODE-STYLE-07`, `DOC-ENG-CODE-STYLE-08`, `DOC-ENG-CODE-STYLE-09`, `DOC-ENG-CODE-STYLE-10`, `DOC-ENG-CODE-STYLE-11`, `DOC-ENG-CODE-STYLE-12`, `DOC-ENG-CODE-STYLE-13`, `DOC-ENG-CODE-STYLE-14`, `DOC-ENG-CODE-STYLE-15`, `DOC-ENG-CODE-STYLE-16`, `DOC-ENG-CODE-STYLE-17`، و `DOC-ENG-CODE-STYLE-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

AnalyzerException (Static/Style/Deprecation).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.code-style",
  "name": "Code Style",
  "persian_name": "سبک کد",
  "number": 90,
  "layer": 2,
  "phase": 1050,
  "group": "code-quality",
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

هنگام پیاده‌سازی یا ممیزی سبک کد، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-CODE-STYLE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
