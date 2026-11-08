# Agent.md — جریان (Stream)

> **شناسه:** DOC-ENG-STREAM-AGENT · **جزء:** جریان (Stream) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی جریان است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** جریان (Stream)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.stream`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-STREAM-`
- **قرارداد:** `EngineContract`
- **گروه:** io · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-STREAM-01`, `DOC-ENG-STREAM-02`, `DOC-ENG-STREAM-03`, `DOC-ENG-STREAM-04`, `DOC-ENG-STREAM-05`, `DOC-ENG-STREAM-06`, `DOC-ENG-STREAM-07`, `DOC-ENG-STREAM-08`, `DOC-ENG-STREAM-09`, `DOC-ENG-STREAM-10`, `DOC-ENG-STREAM-11`, `DOC-ENG-STREAM-12`, `DOC-ENG-STREAM-13`, `DOC-ENG-STREAM-14`, `DOC-ENG-STREAM-15`, `DOC-ENG-STREAM-16`, `DOC-ENG-STREAM-17`، و `DOC-ENG-STREAM-AGENT` (این فایل).

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.stream",
  "name": "Stream",
  "persian_name": "جریان",
  "number": 7,
  "layer": 1,
  "phase": 60,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی جریان، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-STREAM-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
