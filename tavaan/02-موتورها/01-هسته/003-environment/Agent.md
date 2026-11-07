# Agent.md — محیط (Environment)

> **شناسه:** DOC-ENG-ENVIRONMENT-AGENT · **جزء:** محیط (Environment) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی محیط است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** محیط (Environment)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.environment`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-ENVIRONMENT-`
- **قرارداد:** `EngineContract`
- **گروه:** kernel · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-ENVIRONMENT-01`, `DOC-ENG-ENVIRONMENT-02`, `DOC-ENG-ENVIRONMENT-03`, `DOC-ENG-ENVIRONMENT-04`, `DOC-ENG-ENVIRONMENT-05`, `DOC-ENG-ENVIRONMENT-06`, `DOC-ENG-ENVIRONMENT-07`, `DOC-ENG-ENVIRONMENT-08`, `DOC-ENG-ENVIRONMENT-09`, `DOC-ENG-ENVIRONMENT-10`, `DOC-ENG-ENVIRONMENT-11`, `DOC-ENG-ENVIRONMENT-12`, `DOC-ENG-ENVIRONMENT-13`, `DOC-ENG-ENVIRONMENT-14`, `DOC-ENG-ENVIRONMENT-15`, `DOC-ENG-ENVIRONMENT-16`, `DOC-ENG-ENVIRONMENT-17`، و `DOC-ENG-ENVIRONMENT-AGENT` (این فایل).

## وابستگی‌ها

موتور 1 — ErrorHandler (مدیریت خطا)

## استثناهای اختصاصی

BootstrapException (BootstrapPhase/BootstrapDependency/BootstrapEnvironment)؛ ContainerException (BindingNotFound/BindingCycle/BindingResolution)؛ AutoloaderException (ClassNotFound/ClassMap/Psr4).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.environment",
  "name": "Environment",
  "persian_name": "محیط",
  "number": 3,
  "layer": 0,
  "phase": 20,
  "group": "kernel",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.errorhandler"
  ],
  "swappable": false
}
```

## رفتار انتظاری از ایجنت

هنگام پیاده‌سازی یا ممیزی محیط، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-ENVIRONMENT-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
