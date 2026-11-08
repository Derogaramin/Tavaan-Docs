# Agent.md — تصویر (Image)

> **شناسه:** DOC-ENG-IMAGE-AGENT · **جزء:** تصویر (Image) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی تصویر است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** تصویر (Image)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.image`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-IMAGE-`
- **قرارداد:** `EngineContract`
- **گروه:** io · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-IMAGE-01`, `DOC-ENG-IMAGE-02`, `DOC-ENG-IMAGE-03`, `DOC-ENG-IMAGE-04`, `DOC-ENG-IMAGE-05`, `DOC-ENG-IMAGE-06`, `DOC-ENG-IMAGE-07`, `DOC-ENG-IMAGE-08`, `DOC-ENG-IMAGE-09`, `DOC-ENG-IMAGE-10`, `DOC-ENG-IMAGE-11`, `DOC-ENG-IMAGE-12`, `DOC-ENG-IMAGE-13`, `DOC-ENG-IMAGE-14`, `DOC-ENG-IMAGE-15`, `DOC-ENG-IMAGE-16`, `DOC-ENG-IMAGE-17`، و `DOC-ENG-IMAGE-AGENT` (این فایل).

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.image",
  "name": "Image",
  "persian_name": "تصویر",
  "number": 11,
  "layer": 2,
  "phase": 100,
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

هنگام پیاده‌سازی یا ممیزی تصویر، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-IMAGE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
