# Agent.md — منابع (Asset)

> **شناسه:** DOC-ENG-ASSET-AGENT · **جزء:** منابع (Asset) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی منابع است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** منابع (Asset)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.asset`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-ASSET-`
- **قرارداد:** `EngineContract`
- **گروه:** presentation · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-ASSET-01`, `DOC-ENG-ASSET-02`, `DOC-ENG-ASSET-03`, `DOC-ENG-ASSET-04`, `DOC-ENG-ASSET-05`, `DOC-ENG-ASSET-06`, `DOC-ENG-ASSET-07`, `DOC-ENG-ASSET-08`, `DOC-ENG-ASSET-09`, `DOC-ENG-ASSET-10`, `DOC-ENG-ASSET-11`, `DOC-ENG-ASSET-12`, `DOC-ENG-ASSET-13`, `DOC-ENG-ASSET-14`, `DOC-ENG-ASSET-15`, `DOC-ENG-ASSET-16`, `DOC-ENG-ASSET-17`، و `DOC-ENG-ASSET-AGENT` (این فایل).

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.asset",
  "name": "Asset",
  "persian_name": "منابع",
  "number": 44,
  "layer": 2,
  "phase": 560,
  "group": "presentation",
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

هنگام پیاده‌سازی یا ممیزی منابع، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-ASSET-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
