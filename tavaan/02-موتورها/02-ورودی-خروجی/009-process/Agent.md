# Agent.md — فرایند (Process)

> **شناسه:** DOC-ENG-PROCESS-AGENT · **جزء:** فرایند (Process) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی فرایند است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** فرایند (Process)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.process`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-PROCESS-`
- **قرارداد:** `EngineContract`
- **گروه:** io · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-PROCESS-01`, `DOC-ENG-PROCESS-02`, `DOC-ENG-PROCESS-03`, `DOC-ENG-PROCESS-04`, `DOC-ENG-PROCESS-05`, `DOC-ENG-PROCESS-06`, `DOC-ENG-PROCESS-07`, `DOC-ENG-PROCESS-08`, `DOC-ENG-PROCESS-09`, `DOC-ENG-PROCESS-10`, `DOC-ENG-PROCESS-11`, `DOC-ENG-PROCESS-12`, `DOC-ENG-PROCESS-13`, `DOC-ENG-PROCESS-14`, `DOC-ENG-PROCESS-15`, `DOC-ENG-PROCESS-16`, `DOC-ENG-PROCESS-17`، و `DOC-ENG-PROCESS-AGENT` (این فایل).

## وابستگی‌ها

موتور 7 — Stream (جریان)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.process",
  "name": "Process",
  "persian_name": "فرایند",
  "number": 9,
  "layer": 2,
  "phase": 80,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.stream"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی فرایند، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-PROCESS-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
