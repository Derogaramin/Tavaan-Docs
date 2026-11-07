# Agent.md — پیکربندی (Config)

> **شناسه:** DOC-ENG-CONFIG-AGENT · **جزء:** پیکربندی (Config) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی پیکربندی است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** پیکربندی (Config)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.config`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-CONFIG-`
- **قرارداد:** `EngineContract`
- **گروه:** kernel · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-CONFIG-01`, `DOC-ENG-CONFIG-02`, `DOC-ENG-CONFIG-03`, `DOC-ENG-CONFIG-04`, `DOC-ENG-CONFIG-05`, `DOC-ENG-CONFIG-06`, `DOC-ENG-CONFIG-07`, `DOC-ENG-CONFIG-08`, `DOC-ENG-CONFIG-09`, `DOC-ENG-CONFIG-10`, `DOC-ENG-CONFIG-11`, `DOC-ENG-CONFIG-12`, `DOC-ENG-CONFIG-13`, `DOC-ENG-CONFIG-14`, `DOC-ENG-CONFIG-15`, `DOC-ENG-CONFIG-16`, `DOC-ENG-CONFIG-17`، و `DOC-ENG-CONFIG-AGENT` (این فایل).

## وابستگی‌ها

موتور 3 — Environment (محیط)

## استثناهای اختصاصی

BootstrapException (BootstrapPhase/BootstrapDependency/BootstrapEnvironment)؛ ContainerException (BindingNotFound/BindingCycle/BindingResolution)؛ AutoloaderException (ClassNotFound/ClassMap/Psr4).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.config",
  "name": "Config",
  "persian_name": "پیکربندی",
  "number": 4,
  "layer": 1,
  "phase": 30,
  "group": "kernel",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.environment"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی پیکربندی، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-CONFIG-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
