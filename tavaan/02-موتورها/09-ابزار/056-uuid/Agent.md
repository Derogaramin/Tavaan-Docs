# Agent.md — شناسهٔ یکتا (UUID)

> **شناسه:** DOC-ENG-UUID-AGENT · **جزء:** شناسهٔ یکتا (UUID) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی شناسهٔ یکتا است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** شناسهٔ یکتا (UUID)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.uuid`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-UUID-`
- **قرارداد:** `EngineContract`
- **گروه:** utility · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-UUID-01`, `DOC-ENG-UUID-02`, `DOC-ENG-UUID-03`, `DOC-ENG-UUID-04`, `DOC-ENG-UUID-05`, `DOC-ENG-UUID-06`, `DOC-ENG-UUID-07`, `DOC-ENG-UUID-08`, `DOC-ENG-UUID-09`, `DOC-ENG-UUID-10`, `DOC-ENG-UUID-11`, `DOC-ENG-UUID-12`, `DOC-ENG-UUID-13`, `DOC-ENG-UUID-14`, `DOC-ENG-UUID-15`, `DOC-ENG-UUID-16`, `DOC-ENG-UUID-17`، و `DOC-ENG-UUID-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.uuid",
  "name": "UUID",
  "persian_name": "شناسهٔ یکتا",
  "number": 56,
  "layer": 0,
  "phase": 190,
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

هنگام پیاده‌سازی یا ممیزی شناسهٔ یکتا، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-UUID-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
