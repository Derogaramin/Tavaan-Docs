# Agent.md — تم (Theme)

> **شناسه:** DOC-ENG-THEME-AGENT · **جزء:** تم (Theme) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی تم است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** تم (Theme)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.theme`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-THEME-`
- **قرارداد:** `EngineContract`
- **گروه:** presentation · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-THEME-01`, `DOC-ENG-THEME-02`, `DOC-ENG-THEME-03`, `DOC-ENG-THEME-04`, `DOC-ENG-THEME-05`, `DOC-ENG-THEME-06`, `DOC-ENG-THEME-07`, `DOC-ENG-THEME-08`, `DOC-ENG-THEME-09`, `DOC-ENG-THEME-10`, `DOC-ENG-THEME-11`, `DOC-ENG-THEME-12`, `DOC-ENG-THEME-13`, `DOC-ENG-THEME-14`, `DOC-ENG-THEME-15`, `DOC-ENG-THEME-16`, `DOC-ENG-THEME-17`، و `DOC-ENG-THEME-AGENT` (این فایل).

## وابستگی‌ها

موتور 42 — View (نما)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.theme",
  "name": "Theme",
  "persian_name": "تم",
  "number": 43,
  "layer": 2,
  "phase": 550,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.view"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی تم، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-THEME-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
