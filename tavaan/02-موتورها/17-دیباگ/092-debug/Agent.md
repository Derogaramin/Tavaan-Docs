# Agent.md — دیباگ (Debug)

> **شناسه:** DOC-ENG-DEBUG-AGENT · **جزء:** دیباگ (Debug) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی دیباگ است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** دیباگ (Debug)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.debug`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-DEBUG-`
- **قرارداد:** `EngineContract`
- **گروه:** debug · **لایه:** 2 · **پروفایل:** ['dev']

## شناسه‌های جنبه‌ای

`DOC-ENG-DEBUG-01`, `DOC-ENG-DEBUG-02`, `DOC-ENG-DEBUG-03`, `DOC-ENG-DEBUG-04`, `DOC-ENG-DEBUG-05`, `DOC-ENG-DEBUG-06`, `DOC-ENG-DEBUG-07`, `DOC-ENG-DEBUG-08`, `DOC-ENG-DEBUG-09`, `DOC-ENG-DEBUG-10`, `DOC-ENG-DEBUG-11`, `DOC-ENG-DEBUG-12`, `DOC-ENG-DEBUG-13`, `DOC-ENG-DEBUG-14`, `DOC-ENG-DEBUG-15`, `DOC-ENG-DEBUG-16`, `DOC-ENG-DEBUG-17`، و `DOC-ENG-DEBUG-AGENT` (این فایل).

## وابستگی‌ها

موتور 5 — Container (کانتینر)

## استثناهای اختصاصی

DebugException (Dump/Profile/Emit).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.debug",
  "name": "Debug",
  "persian_name": "دیباگ",
  "number": 92,
  "layer": 2,
  "phase": 1070,
  "group": "debug",
  "profile": [
    "dev"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.container"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی دیباگ، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-DEBUG-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
