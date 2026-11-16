# Agent.md — ULID (ULID)

> **شناسه:** DOC-ENG-ULID-AGENT · **جزء:** ULID (ULID) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی ULID است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** ULID (ULID)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.ulid`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-ULID-`
- **قرارداد:** `EngineContract`
- **گروه:** utility · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-ULID-01`, `DOC-ENG-ULID-02`, `DOC-ENG-ULID-03`, `DOC-ENG-ULID-04`, `DOC-ENG-ULID-05`, `DOC-ENG-ULID-06`, `DOC-ENG-ULID-07`, `DOC-ENG-ULID-08`, `DOC-ENG-ULID-09`, `DOC-ENG-ULID-10`, `DOC-ENG-ULID-11`, `DOC-ENG-ULID-12`, `DOC-ENG-ULID-13`, `DOC-ENG-ULID-14`, `DOC-ENG-ULID-15`, `DOC-ENG-ULID-16`, `DOC-ENG-ULID-17`، و `DOC-ENG-ULID-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.ulid",
  "name": "ULID",
  "persian_name": "ULID",
  "number": 120,
  "layer": 0,
  "phase": 192,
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

هنگام پیاده‌سازی یا ممیزی ULID، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-ULID-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
