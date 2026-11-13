# Agent.md — میان‌افزار (Middleware)

> **شناسه:** DOC-ENG-MIDDLEWARE-AGENT · **جزء:** میان‌افزار (Middleware) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی میان‌افزار است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** میان‌افزار (Middleware)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.middleware`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-MIDDLEWARE-`
- **قرارداد:** `EngineContract`
- **گروه:** presentation · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-MIDDLEWARE-01`, `DOC-ENG-MIDDLEWARE-02`, `DOC-ENG-MIDDLEWARE-03`, `DOC-ENG-MIDDLEWARE-04`, `DOC-ENG-MIDDLEWARE-05`, `DOC-ENG-MIDDLEWARE-06`, `DOC-ENG-MIDDLEWARE-07`, `DOC-ENG-MIDDLEWARE-08`, `DOC-ENG-MIDDLEWARE-09`, `DOC-ENG-MIDDLEWARE-10`, `DOC-ENG-MIDDLEWARE-11`, `DOC-ENG-MIDDLEWARE-12`, `DOC-ENG-MIDDLEWARE-13`, `DOC-ENG-MIDDLEWARE-14`, `DOC-ENG-MIDDLEWARE-15`, `DOC-ENG-MIDDLEWARE-16`, `DOC-ENG-MIDDLEWARE-17`، و `DOC-ENG-MIDDLEWARE-AGENT` (این فایل).

## وابستگی‌ها

موتور 38 — Request (درخواست)، موتور 39 — Response (پاسخ)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.middleware",
  "name": "Middleware",
  "persian_name": "میان‌افزار",
  "number": 40,
  "layer": 2,
  "phase": 520,
  "group": "presentation",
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

هنگام پیاده‌سازی یا ممیزی میان‌افزار، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-MIDDLEWARE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
