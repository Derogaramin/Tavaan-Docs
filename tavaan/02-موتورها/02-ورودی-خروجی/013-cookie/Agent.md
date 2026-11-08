# Agent.md — کوکی (Cookie)

> **شناسه:** DOC-ENG-COOKIE-AGENT · **جزء:** کوکی (Cookie) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی کوکی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** کوکی (Cookie)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.cookie`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-COOKIE-`
- **قرارداد:** `EngineContract`
- **گروه:** io · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-COOKIE-01`, `DOC-ENG-COOKIE-02`, `DOC-ENG-COOKIE-03`, `DOC-ENG-COOKIE-04`, `DOC-ENG-COOKIE-05`, `DOC-ENG-COOKIE-06`, `DOC-ENG-COOKIE-07`, `DOC-ENG-COOKIE-08`, `DOC-ENG-COOKIE-09`, `DOC-ENG-COOKIE-10`, `DOC-ENG-COOKIE-11`, `DOC-ENG-COOKIE-12`, `DOC-ENG-COOKIE-13`, `DOC-ENG-COOKIE-14`, `DOC-ENG-COOKIE-15`, `DOC-ENG-COOKIE-16`, `DOC-ENG-COOKIE-17`، و `DOC-ENG-COOKIE-AGENT` (این فایل).

## وابستگی‌ها

موتور 38 — Request (درخواست)، موتور 39 — Response (پاسخ)

## استثناهای اختصاصی

FileException (NotFound/Permission/Write/PathTraversal)؛ NetworkException (Http Client)؛ ProcessException (Native/Disabled).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.cookie",
  "name": "Cookie",
  "persian_name": "کوکی",
  "number": 13,
  "layer": 2,
  "phase": 120,
  "group": "io",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.request",
    "engine.response"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی کوکی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-COOKIE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
