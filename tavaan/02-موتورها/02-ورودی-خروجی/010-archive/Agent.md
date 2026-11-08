# Agent.md — آرشیو (Archive)

> **شناسه:** DOC-ENG-ARCHIVE-AGENT · **جزء:** آرشیو (Archive) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی آرشیو است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** آرشیو (Archive)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.archive`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-ARCHIVE-`
- **قرارداد:** `EngineContract`
- **گروه:** io · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-ARCHIVE-01`, `DOC-ENG-ARCHIVE-02`, `DOC-ENG-ARCHIVE-03`, `DOC-ENG-ARCHIVE-04`, `DOC-ENG-ARCHIVE-05`, `DOC-ENG-ARCHIVE-06`, `DOC-ENG-ARCHIVE-07`, `DOC-ENG-ARCHIVE-08`, `DOC-ENG-ARCHIVE-09`, `DOC-ENG-ARCHIVE-10`, `DOC-ENG-ARCHIVE-11`, `DOC-ENG-ARCHIVE-12`, `DOC-ENG-ARCHIVE-13`, `DOC-ENG-ARCHIVE-14`, `DOC-ENG-ARCHIVE-15`, `DOC-ENG-ARCHIVE-16`, `DOC-ENG-ARCHIVE-17`، و `DOC-ENG-ARCHIVE-AGENT` (این فایل).

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.archive",
  "name": "Archive",
  "persian_name": "آرشیو",
  "number": 10,
  "layer": 2,
  "phase": 90,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.file"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی آرشیو، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-ARCHIVE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
