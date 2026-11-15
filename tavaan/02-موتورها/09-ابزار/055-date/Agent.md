# Agent.md — تاریخ (Date)

> **شناسه:** DOC-ENG-DATE-AGENT · **جزء:** تاریخ (Date) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی تاریخ است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** تاریخ (Date)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.date`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-DATE-`
- **قرارداد:** `EngineContract`
- **گروه:** utility · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-DATE-01`, `DOC-ENG-DATE-02`, `DOC-ENG-DATE-03`, `DOC-ENG-DATE-04`, `DOC-ENG-DATE-05`, `DOC-ENG-DATE-06`, `DOC-ENG-DATE-07`, `DOC-ENG-DATE-08`, `DOC-ENG-DATE-09`, `DOC-ENG-DATE-10`, `DOC-ENG-DATE-11`, `DOC-ENG-DATE-12`, `DOC-ENG-DATE-13`, `DOC-ENG-DATE-14`, `DOC-ENG-DATE-15`, `DOC-ENG-DATE-16`, `DOC-ENG-DATE-17`، و `DOC-ENG-DATE-AGENT` (این فایل).

## وابستگی‌ها

موتور 119 — Clock (ساعت)

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.date",
  "name": "Date",
  "persian_name": "تاریخ",
  "number": 55,
  "layer": 0,
  "phase": 180,
  "group": "utility",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.clock"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی تاریخ، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-DATE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
