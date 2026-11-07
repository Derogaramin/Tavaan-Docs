# Agent.md — مدیریت خطا (ErrorHandler)

> **شناسه:** DOC-ENG-ERRORHANDLER-AGENT · **جزء:** مدیریت خطا (ErrorHandler) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی مدیریت خطا است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** مدیریت خطا (ErrorHandler)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.errorhandler`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-ERRORHANDLER-`
- **قرارداد:** `EngineContract`
- **گروه:** kernel · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-ERRORHANDLER-01`, `DOC-ENG-ERRORHANDLER-02`, `DOC-ENG-ERRORHANDLER-03`, `DOC-ENG-ERRORHANDLER-04`, `DOC-ENG-ERRORHANDLER-05`, `DOC-ENG-ERRORHANDLER-06`, `DOC-ENG-ERRORHANDLER-07`, `DOC-ENG-ERRORHANDLER-08`, `DOC-ENG-ERRORHANDLER-09`, `DOC-ENG-ERRORHANDLER-10`, `DOC-ENG-ERRORHANDLER-11`, `DOC-ENG-ERRORHANDLER-12`, `DOC-ENG-ERRORHANDLER-13`, `DOC-ENG-ERRORHANDLER-14`, `DOC-ENG-ERRORHANDLER-15`, `DOC-ENG-ERRORHANDLER-16`, `DOC-ENG-ERRORHANDLER-17`، و `DOC-ENG-ERRORHANDLER-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

BootstrapException (BootstrapPhase/BootstrapDependency/BootstrapEnvironment)؛ ContainerException (BindingNotFound/BindingCycle/BindingResolution)؛ AutoloaderException (ClassNotFound/ClassMap/Psr4).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.errorhandler",
  "name": "ErrorHandler",
  "persian_name": "مدیریت خطا",
  "number": 1,
  "layer": 0,
  "phase": 0,
  "group": "kernel",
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

هنگام پیاده‌سازی یا ممیزی مدیریت خطا، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-ERRORHANDLER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
