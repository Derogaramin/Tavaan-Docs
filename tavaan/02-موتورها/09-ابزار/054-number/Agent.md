# Agent.md — عدد (Number)

> **شناسه:** DOC-ENG-NUMBER-AGENT · **جزء:** عدد (Number) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی عدد است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** عدد (Number)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.number`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-NUMBER-`
- **قرارداد:** `EngineContract`
- **گروه:** utility · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-NUMBER-01`, `DOC-ENG-NUMBER-02`, `DOC-ENG-NUMBER-03`, `DOC-ENG-NUMBER-04`, `DOC-ENG-NUMBER-05`, `DOC-ENG-NUMBER-06`, `DOC-ENG-NUMBER-07`, `DOC-ENG-NUMBER-08`, `DOC-ENG-NUMBER-09`, `DOC-ENG-NUMBER-10`, `DOC-ENG-NUMBER-11`, `DOC-ENG-NUMBER-12`, `DOC-ENG-NUMBER-13`, `DOC-ENG-NUMBER-14`, `DOC-ENG-NUMBER-15`, `DOC-ENG-NUMBER-16`, `DOC-ENG-NUMBER-17`، و `DOC-ENG-NUMBER-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.number",
  "name": "Number",
  "persian_name": "عدد",
  "number": 54,
  "layer": 0,
  "phase": 170,
  "group": "utility",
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

هنگام پیاده‌سازی یا ممیزی عدد، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-NUMBER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
