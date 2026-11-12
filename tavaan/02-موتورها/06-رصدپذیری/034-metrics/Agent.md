# Agent.md — معیارها (Metrics)

> **شناسه:** DOC-ENG-METRICS-AGENT · **جزء:** معیارها (Metrics) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی معیارها است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** معیارها (Metrics)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.metrics`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-METRICS-`
- **قرارداد:** `EngineContract`
- **گروه:** observability · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-METRICS-01`, `DOC-ENG-METRICS-02`, `DOC-ENG-METRICS-03`, `DOC-ENG-METRICS-04`, `DOC-ENG-METRICS-05`, `DOC-ENG-METRICS-06`, `DOC-ENG-METRICS-07`, `DOC-ENG-METRICS-08`, `DOC-ENG-METRICS-09`, `DOC-ENG-METRICS-10`, `DOC-ENG-METRICS-11`, `DOC-ENG-METRICS-12`, `DOC-ENG-METRICS-13`, `DOC-ENG-METRICS-14`, `DOC-ENG-METRICS-15`, `DOC-ENG-METRICS-16`, `DOC-ENG-METRICS-17`، و `DOC-ENG-METRICS-AGENT` (این فایل).

## وابستگی‌ها

موتور 62 — Cache (کش)

## استثناهای اختصاصی

InfrastructureException (Logger/Cache/Queue) زمانی که خود زیرساخت شکست می‌خورد.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.metrics",
  "name": "Metrics",
  "persian_name": "معیارها",
  "number": 34,
  "layer": 2,
  "phase": 460,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.cache"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی معیارها، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-METRICS-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
