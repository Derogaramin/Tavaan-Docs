# Agent.md — JSON (JSON)

> **شناسه:** DOC-ENG-JSON-AGENT · **جزء:** JSON (JSON) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی JSON است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** JSON (JSON)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.json`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-JSON-`
- **قرارداد:** `EngineContract`
- **گروه:** utility · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-JSON-01`, `DOC-ENG-JSON-02`, `DOC-ENG-JSON-03`, `DOC-ENG-JSON-04`, `DOC-ENG-JSON-05`, `DOC-ENG-JSON-06`, `DOC-ENG-JSON-07`, `DOC-ENG-JSON-08`, `DOC-ENG-JSON-09`, `DOC-ENG-JSON-10`, `DOC-ENG-JSON-11`, `DOC-ENG-JSON-12`, `DOC-ENG-JSON-13`, `DOC-ENG-JSON-14`, `DOC-ENG-JSON-15`, `DOC-ENG-JSON-16`, `DOC-ENG-JSON-17`، و `DOC-ENG-JSON-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.json",
  "name": "JSON",
  "persian_name": "JSON",
  "number": 60,
  "layer": 0,
  "phase": 201,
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

هنگام پیاده‌سازی یا ممیزی JSON، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-JSON-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
