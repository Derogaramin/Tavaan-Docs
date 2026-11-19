# Agent.md — تحلیل‌گر ایستا (Static Analyzer)

> **شناسه:** DOC-ENG-STATIC-ANALYZER-AGENT · **جزء:** تحلیل‌گر ایستا (Static Analyzer) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی تحلیل‌گر ایستا است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** تحلیل‌گر ایستا (Static Analyzer)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.static-analyzer`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-STATIC-ANALYZER-`
- **قرارداد:** `EngineContract`
- **گروه:** code-quality · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-STATIC-ANALYZER-01`, `DOC-ENG-STATIC-ANALYZER-02`, `DOC-ENG-STATIC-ANALYZER-03`, `DOC-ENG-STATIC-ANALYZER-04`, `DOC-ENG-STATIC-ANALYZER-05`, `DOC-ENG-STATIC-ANALYZER-06`, `DOC-ENG-STATIC-ANALYZER-07`, `DOC-ENG-STATIC-ANALYZER-08`, `DOC-ENG-STATIC-ANALYZER-09`, `DOC-ENG-STATIC-ANALYZER-10`, `DOC-ENG-STATIC-ANALYZER-11`, `DOC-ENG-STATIC-ANALYZER-12`, `DOC-ENG-STATIC-ANALYZER-13`, `DOC-ENG-STATIC-ANALYZER-14`, `DOC-ENG-STATIC-ANALYZER-15`, `DOC-ENG-STATIC-ANALYZER-16`, `DOC-ENG-STATIC-ANALYZER-17`، و `DOC-ENG-STATIC-ANALYZER-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

AnalyzerException (Static/Style/Deprecation).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.static-analyzer",
  "name": "Static Analyzer",
  "persian_name": "تحلیل‌گر ایستا",
  "number": 89,
  "layer": 2,
  "phase": 1040,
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

هنگام پیاده‌سازی یا ممیزی تحلیل‌گر ایستا، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-STATIC-ANALYZER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
