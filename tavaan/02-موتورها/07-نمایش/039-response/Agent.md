# Agent.md — پاسخ (Response)

> **شناسه:** DOC-ENG-RESPONSE-AGENT · **جزء:** پاسخ (Response) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی پاسخ است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** پاسخ (Response)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.response`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-RESPONSE-`
- **قرارداد:** `EngineContract`
- **گروه:** presentation · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-RESPONSE-01`, `DOC-ENG-RESPONSE-02`, `DOC-ENG-RESPONSE-03`, `DOC-ENG-RESPONSE-04`, `DOC-ENG-RESPONSE-05`, `DOC-ENG-RESPONSE-06`, `DOC-ENG-RESPONSE-07`, `DOC-ENG-RESPONSE-08`, `DOC-ENG-RESPONSE-09`, `DOC-ENG-RESPONSE-10`, `DOC-ENG-RESPONSE-11`, `DOC-ENG-RESPONSE-12`, `DOC-ENG-RESPONSE-13`, `DOC-ENG-RESPONSE-14`, `DOC-ENG-RESPONSE-15`, `DOC-ENG-RESPONSE-16`, `DOC-ENG-RESPONSE-17`، و `DOC-ENG-RESPONSE-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.response",
  "name": "Response",
  "persian_name": "پاسخ",
  "number": 39,
  "layer": 2,
  "phase": 510,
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

هنگام پیاده‌سازی یا ممیزی پاسخ، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-RESPONSE-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
