# Agent.md — مسیریاب (Router)

> **شناسه:** DOC-ENG-ROUTER-AGENT · **جزء:** مسیریاب (Router) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی مسیریاب است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** مسیریاب (Router)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.router`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-ROUTER-`
- **قرارداد:** `EngineContract`
- **گروه:** presentation · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-ROUTER-01`, `DOC-ENG-ROUTER-02`, `DOC-ENG-ROUTER-03`, `DOC-ENG-ROUTER-04`, `DOC-ENG-ROUTER-05`, `DOC-ENG-ROUTER-06`, `DOC-ENG-ROUTER-07`, `DOC-ENG-ROUTER-08`, `DOC-ENG-ROUTER-09`, `DOC-ENG-ROUTER-10`, `DOC-ENG-ROUTER-11`, `DOC-ENG-ROUTER-12`, `DOC-ENG-ROUTER-13`, `DOC-ENG-ROUTER-14`, `DOC-ENG-ROUTER-15`, `DOC-ENG-ROUTER-16`, `DOC-ENG-ROUTER-17`، و `DOC-ENG-ROUTER-AGENT` (این فایل).

## وابستگی‌ها

موتور 38 — Request (درخواست)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.router",
  "name": "Router",
  "persian_name": "مسیریاب",
  "number": 41,
  "layer": 2,
  "phase": 530,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.request"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی مسیریاب، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-ROUTER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
