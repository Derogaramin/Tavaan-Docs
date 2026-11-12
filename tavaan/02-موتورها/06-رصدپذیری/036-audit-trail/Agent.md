# Agent.md — رد ممیزی (Audit Trail)

> **شناسه:** DOC-ENG-AUDIT-TRAIL-AGENT · **جزء:** رد ممیزی (Audit Trail) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی رد ممیزی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** رد ممیزی (Audit Trail)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.audit-trail`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-AUDIT-TRAIL-`
- **قرارداد:** `EngineContract`
- **گروه:** observability · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-AUDIT-TRAIL-01`, `DOC-ENG-AUDIT-TRAIL-02`, `DOC-ENG-AUDIT-TRAIL-03`, `DOC-ENG-AUDIT-TRAIL-04`, `DOC-ENG-AUDIT-TRAIL-05`, `DOC-ENG-AUDIT-TRAIL-06`, `DOC-ENG-AUDIT-TRAIL-07`, `DOC-ENG-AUDIT-TRAIL-08`, `DOC-ENG-AUDIT-TRAIL-09`, `DOC-ENG-AUDIT-TRAIL-10`, `DOC-ENG-AUDIT-TRAIL-11`, `DOC-ENG-AUDIT-TRAIL-12`, `DOC-ENG-AUDIT-TRAIL-13`, `DOC-ENG-AUDIT-TRAIL-14`, `DOC-ENG-AUDIT-TRAIL-15`, `DOC-ENG-AUDIT-TRAIL-16`, `DOC-ENG-AUDIT-TRAIL-17`، و `DOC-ENG-AUDIT-TRAIL-AGENT` (این فایل).

## وابستگی‌ها

موتور 33 — Logger (ثبت‌گر)، موتور 30 — Audit (ممیزی)

## استثناهای اختصاصی

InfrastructureException (Logger/Cache/Queue) زمانی که خود زیرساخت شکست می‌خورد.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.audit-trail",
  "name": "Audit Trail",
  "persian_name": "رد ممیزی",
  "number": 36,
  "layer": 2,
  "phase": 480,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.logger",
    "engine.audit"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی رد ممیزی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-AUDIT-TRAIL-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
