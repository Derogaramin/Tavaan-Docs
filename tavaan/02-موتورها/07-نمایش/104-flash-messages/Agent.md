# Agent.md — پیام‌های یک‌بارمصرف (Flash Messages)

> **شناسه:** DOC-ENG-FLASH-MESSAGES-AGENT · **جزء:** پیام‌های یک‌بارمصرف (Flash Messages) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی پیام‌های یک‌بارمصرف است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** پیام‌های یک‌بارمصرف (Flash Messages)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.flash-messages`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-FLASH-MESSAGES-`
- **قرارداد:** `EngineContract`
- **گروه:** presentation · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-FLASH-MESSAGES-01`, `DOC-ENG-FLASH-MESSAGES-02`, `DOC-ENG-FLASH-MESSAGES-03`, `DOC-ENG-FLASH-MESSAGES-04`, `DOC-ENG-FLASH-MESSAGES-05`, `DOC-ENG-FLASH-MESSAGES-06`, `DOC-ENG-FLASH-MESSAGES-07`, `DOC-ENG-FLASH-MESSAGES-08`, `DOC-ENG-FLASH-MESSAGES-09`, `DOC-ENG-FLASH-MESSAGES-10`, `DOC-ENG-FLASH-MESSAGES-11`, `DOC-ENG-FLASH-MESSAGES-12`, `DOC-ENG-FLASH-MESSAGES-13`, `DOC-ENG-FLASH-MESSAGES-14`, `DOC-ENG-FLASH-MESSAGES-15`, `DOC-ENG-FLASH-MESSAGES-16`, `DOC-ENG-FLASH-MESSAGES-17`، و `DOC-ENG-FLASH-MESSAGES-AGENT` (این فایل).

## وابستگی‌ها

موتور 31 — Session (نشست)، موتور 42 — View (نما)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.flash-messages",
  "name": "Flash Messages",
  "persian_name": "پیام‌های یک‌بارمصرف",
  "number": 104,
  "layer": 2,
  "phase": 570,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.session",
    "engine.view"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی پیام‌های یک‌بارمصرف، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-FLASH-MESSAGES-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
