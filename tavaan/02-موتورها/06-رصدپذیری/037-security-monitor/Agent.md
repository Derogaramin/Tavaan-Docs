# Agent.md — پایش امنیت (Security Monitor)

> **شناسه:** DOC-ENG-SECURITY-MONITOR-AGENT · **جزء:** پایش امنیت (Security Monitor) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی پایش امنیت است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** پایش امنیت (Security Monitor)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.security-monitor`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-SECURITY-MONITOR-`
- **قرارداد:** `EngineContract`
- **گروه:** observability · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-SECURITY-MONITOR-01`, `DOC-ENG-SECURITY-MONITOR-02`, `DOC-ENG-SECURITY-MONITOR-03`, `DOC-ENG-SECURITY-MONITOR-04`, `DOC-ENG-SECURITY-MONITOR-05`, `DOC-ENG-SECURITY-MONITOR-06`, `DOC-ENG-SECURITY-MONITOR-07`, `DOC-ENG-SECURITY-MONITOR-08`, `DOC-ENG-SECURITY-MONITOR-09`, `DOC-ENG-SECURITY-MONITOR-10`, `DOC-ENG-SECURITY-MONITOR-11`, `DOC-ENG-SECURITY-MONITOR-12`, `DOC-ENG-SECURITY-MONITOR-13`, `DOC-ENG-SECURITY-MONITOR-14`, `DOC-ENG-SECURITY-MONITOR-15`, `DOC-ENG-SECURITY-MONITOR-16`, `DOC-ENG-SECURITY-MONITOR-17`، و `DOC-ENG-SECURITY-MONITOR-AGENT` (این فایل).

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## استثناهای اختصاصی

InfrastructureException (Logger/Cache/Queue) زمانی که خود زیرساخت شکست می‌خورد.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.security-monitor",
  "name": "Security Monitor",
  "persian_name": "پایش امنیت",
  "number": 37,
  "layer": 2,
  "phase": 490,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.config"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی پایش امنیت، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-SECURITY-MONITOR-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
