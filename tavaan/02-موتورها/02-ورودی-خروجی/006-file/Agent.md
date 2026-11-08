# Agent.md — فایل (File)

> **شناسه:** DOC-ENG-FILE-AGENT · **جزء:** فایل (File) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی فایل است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** فایل (File)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.file`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-FILE-`
- **قرارداد:** `EngineContract`
- **گروه:** io · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-FILE-01`, `DOC-ENG-FILE-02`, `DOC-ENG-FILE-03`, `DOC-ENG-FILE-04`, `DOC-ENG-FILE-05`, `DOC-ENG-FILE-06`, `DOC-ENG-FILE-07`, `DOC-ENG-FILE-08`, `DOC-ENG-FILE-09`, `DOC-ENG-FILE-10`, `DOC-ENG-FILE-11`, `DOC-ENG-FILE-12`, `DOC-ENG-FILE-13`, `DOC-ENG-FILE-14`, `DOC-ENG-FILE-15`, `DOC-ENG-FILE-16`, `DOC-ENG-FILE-17`، و `DOC-ENG-FILE-AGENT` (این فایل).

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.file",
  "name": "File",
  "persian_name": "فایل",
  "number": 6,
  "layer": 1,
  "phase": 50,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.config"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی فایل، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-FILE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
