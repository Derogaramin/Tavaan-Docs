# Agent.md — محافظ منسوخی (Deprecation Guard)

> **شناسه:** DOC-ENG-DEPRECATION-GUARD-AGENT · **جزء:** محافظ منسوخی (Deprecation Guard) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی محافظ منسوخی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** محافظ منسوخی (Deprecation Guard)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.deprecation-guard`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-DEPRECATION-GUARD-`
- **قرارداد:** `EngineContract`
- **گروه:** code-quality · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-DEPRECATION-GUARD-01`, `DOC-ENG-DEPRECATION-GUARD-02`, `DOC-ENG-DEPRECATION-GUARD-03`, `DOC-ENG-DEPRECATION-GUARD-04`, `DOC-ENG-DEPRECATION-GUARD-05`, `DOC-ENG-DEPRECATION-GUARD-06`, `DOC-ENG-DEPRECATION-GUARD-07`, `DOC-ENG-DEPRECATION-GUARD-08`, `DOC-ENG-DEPRECATION-GUARD-09`, `DOC-ENG-DEPRECATION-GUARD-10`, `DOC-ENG-DEPRECATION-GUARD-11`, `DOC-ENG-DEPRECATION-GUARD-12`, `DOC-ENG-DEPRECATION-GUARD-13`, `DOC-ENG-DEPRECATION-GUARD-14`, `DOC-ENG-DEPRECATION-GUARD-15`, `DOC-ENG-DEPRECATION-GUARD-16`, `DOC-ENG-DEPRECATION-GUARD-17`، و `DOC-ENG-DEPRECATION-GUARD-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

AnalyzerException (Static/Style/Deprecation).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.deprecation-guard",
  "name": "Deprecation Guard",
  "persian_name": "محافظ منسوخی",
  "number": 91,
  "layer": 2,
  "phase": 1060,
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

هنگام پیاده‌سازی یا ممیزی محافظ منسوخی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-DEPRECATION-GUARD-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
