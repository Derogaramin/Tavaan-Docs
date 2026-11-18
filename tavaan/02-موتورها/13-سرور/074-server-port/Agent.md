# Agent.md — پورت سرور (Server Port)

> **شناسه:** DOC-ENG-SERVER-PORT-AGENT · **جزء:** پورت سرور (Server Port) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی پورت سرور است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** پورت سرور (Server Port)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.server-port`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-SERVER-PORT-`
- **قرارداد:** `EngineContract`
- **گروه:** server · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-SERVER-PORT-01`, `DOC-ENG-SERVER-PORT-02`, `DOC-ENG-SERVER-PORT-03`, `DOC-ENG-SERVER-PORT-04`, `DOC-ENG-SERVER-PORT-05`, `DOC-ENG-SERVER-PORT-06`, `DOC-ENG-SERVER-PORT-07`, `DOC-ENG-SERVER-PORT-08`, `DOC-ENG-SERVER-PORT-09`, `DOC-ENG-SERVER-PORT-10`, `DOC-ENG-SERVER-PORT-11`, `DOC-ENG-SERVER-PORT-12`, `DOC-ENG-SERVER-PORT-13`, `DOC-ENG-SERVER-PORT-14`, `DOC-ENG-SERVER-PORT-15`, `DOC-ENG-SERVER-PORT-16`, `DOC-ENG-SERVER-PORT-17`، و `DOC-ENG-SERVER-PORT-AGENT` (این فایل).

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## استثناهای اختصاصی

ServerException (Port/Preload/CLI)؛ CliException (CommandNotFound/Execution/Argument).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.server-port",
  "name": "Server Port",
  "persian_name": "پورت سرور",
  "number": 74,
  "layer": 2,
  "phase": 730,
  "group": "server",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.config"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی پورت سرور، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-SERVER-PORT-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
