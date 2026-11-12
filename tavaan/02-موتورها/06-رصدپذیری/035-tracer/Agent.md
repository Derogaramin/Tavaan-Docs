# Agent.md — ردیاب (Tracer)

> **شناسه:** DOC-ENG-TRACER-AGENT · **جزء:** ردیاب (Tracer) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی ردیاب است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** ردیاب (Tracer)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.tracer`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-TRACER-`
- **قرارداد:** `EngineContract`
- **گروه:** observability · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-TRACER-01`, `DOC-ENG-TRACER-02`, `DOC-ENG-TRACER-03`, `DOC-ENG-TRACER-04`, `DOC-ENG-TRACER-05`, `DOC-ENG-TRACER-06`, `DOC-ENG-TRACER-07`, `DOC-ENG-TRACER-08`, `DOC-ENG-TRACER-09`, `DOC-ENG-TRACER-10`, `DOC-ENG-TRACER-11`, `DOC-ENG-TRACER-12`, `DOC-ENG-TRACER-13`, `DOC-ENG-TRACER-14`, `DOC-ENG-TRACER-15`, `DOC-ENG-TRACER-16`, `DOC-ENG-TRACER-17`، و `DOC-ENG-TRACER-AGENT` (این فایل).

## وابستگی‌ها

موتور 33 — Logger (ثبت‌گر)

## استثناهای اختصاصی

InfrastructureException (Logger/Cache/Queue) زمانی که خود زیرساخت شکست می‌خورد.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.tracer",
  "name": "Tracer",
  "persian_name": "ردیاب",
  "number": 35,
  "layer": 2,
  "phase": 470,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.logger"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی ردیاب، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-TRACER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
