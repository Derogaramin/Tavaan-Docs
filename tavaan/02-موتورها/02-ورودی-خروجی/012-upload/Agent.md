# Agent.md — آپلود (Upload)

> **شناسه:** DOC-ENG-UPLOAD-AGENT · **جزء:** آپلود (Upload) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی آپلود است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** آپلود (Upload)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.upload`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-UPLOAD-`
- **قرارداد:** `EngineContract`
- **گروه:** io · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-UPLOAD-01`, `DOC-ENG-UPLOAD-02`, `DOC-ENG-UPLOAD-03`, `DOC-ENG-UPLOAD-04`, `DOC-ENG-UPLOAD-05`, `DOC-ENG-UPLOAD-06`, `DOC-ENG-UPLOAD-07`, `DOC-ENG-UPLOAD-08`, `DOC-ENG-UPLOAD-09`, `DOC-ENG-UPLOAD-10`, `DOC-ENG-UPLOAD-11`, `DOC-ENG-UPLOAD-12`, `DOC-ENG-UPLOAD-13`, `DOC-ENG-UPLOAD-14`, `DOC-ENG-UPLOAD-15`, `DOC-ENG-UPLOAD-16`, `DOC-ENG-UPLOAD-17`، و `DOC-ENG-UPLOAD-AGENT` (این فایل).

## وابستگی‌ها

موتور 6 — File (فایل)، موتور 11 — Image (تصویر)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.upload",
  "name": "Upload",
  "persian_name": "آپلود",
  "number": 12,
  "layer": 2,
  "phase": 110,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file",
    "engine.image"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی آپلود، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-UPLOAD-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
