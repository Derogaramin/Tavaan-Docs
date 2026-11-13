# Agent.md — درخواست (Request)

> **شناسه:** DOC-ENG-REQUEST-AGENT · **جزء:** درخواست (Request) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی درخواست است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** درخواست (Request)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.request`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-REQUEST-`
- **قرارداد:** `EngineContract`
- **گروه:** presentation · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-REQUEST-01`, `DOC-ENG-REQUEST-02`, `DOC-ENG-REQUEST-03`, `DOC-ENG-REQUEST-04`, `DOC-ENG-REQUEST-05`, `DOC-ENG-REQUEST-06`, `DOC-ENG-REQUEST-07`, `DOC-ENG-REQUEST-08`, `DOC-ENG-REQUEST-09`, `DOC-ENG-REQUEST-10`, `DOC-ENG-REQUEST-11`, `DOC-ENG-REQUEST-12`, `DOC-ENG-REQUEST-13`, `DOC-ENG-REQUEST-14`, `DOC-ENG-REQUEST-15`, `DOC-ENG-REQUEST-16`, `DOC-ENG-REQUEST-17`، و `DOC-ENG-REQUEST-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.request",
  "name": "Request",
  "persian_name": "درخواست",
  "number": 38,
  "layer": 2,
  "phase": 500,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی درخواست، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-REQUEST-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
