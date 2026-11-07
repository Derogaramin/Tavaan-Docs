# Agent.md — بارگذار خودکار (Autoloader)

> **شناسه:** DOC-ENG-AUTOLOADER-AGENT · **جزء:** بارگذار خودکار (Autoloader) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی بارگذار خودکار است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** بارگذار خودکار (Autoloader)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.autoloader`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-AUTOLOADER-`
- **قرارداد:** `EngineContract`
- **گروه:** kernel · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-AUTOLOADER-01`, `DOC-ENG-AUTOLOADER-02`, `DOC-ENG-AUTOLOADER-03`, `DOC-ENG-AUTOLOADER-04`, `DOC-ENG-AUTOLOADER-05`, `DOC-ENG-AUTOLOADER-06`, `DOC-ENG-AUTOLOADER-07`, `DOC-ENG-AUTOLOADER-08`, `DOC-ENG-AUTOLOADER-09`, `DOC-ENG-AUTOLOADER-10`, `DOC-ENG-AUTOLOADER-11`, `DOC-ENG-AUTOLOADER-12`, `DOC-ENG-AUTOLOADER-13`, `DOC-ENG-AUTOLOADER-14`, `DOC-ENG-AUTOLOADER-15`, `DOC-ENG-AUTOLOADER-16`, `DOC-ENG-AUTOLOADER-17`، و `DOC-ENG-AUTOLOADER-AGENT` (این فایل).

## وابستگی‌ها

موتور 1 — ErrorHandler (مدیریت خطا)

## استثناهای اختصاصی

BootstrapException (BootstrapPhase/BootstrapDependency/BootstrapEnvironment)؛ ContainerException (BindingNotFound/BindingCycle/BindingResolution)؛ AutoloaderException (ClassNotFound/ClassMap/Psr4).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.autoloader",
  "name": "Autoloader",
  "persian_name": "بارگذار خودکار",
  "number": 2,
  "layer": 0,
  "phase": 10,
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

هنگام پیاده‌سازی یا ممیزی بارگذار خودکار، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-AUTOLOADER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
