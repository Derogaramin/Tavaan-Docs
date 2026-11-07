# Agent.md — کانتینر (Container)

> **شناسه:** DOC-ENG-CONTAINER-AGENT · **جزء:** کانتینر (Container) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی کانتینر است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** کانتینر (Container)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.container`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-CONTAINER-`
- **قرارداد:** `EngineContract`
- **گروه:** kernel · **لایه:** 0 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-CONTAINER-01`, `DOC-ENG-CONTAINER-02`, `DOC-ENG-CONTAINER-03`, `DOC-ENG-CONTAINER-04`, `DOC-ENG-CONTAINER-05`, `DOC-ENG-CONTAINER-06`, `DOC-ENG-CONTAINER-07`, `DOC-ENG-CONTAINER-08`, `DOC-ENG-CONTAINER-09`, `DOC-ENG-CONTAINER-10`, `DOC-ENG-CONTAINER-11`, `DOC-ENG-CONTAINER-12`, `DOC-ENG-CONTAINER-13`, `DOC-ENG-CONTAINER-14`, `DOC-ENG-CONTAINER-15`, `DOC-ENG-CONTAINER-16`, `DOC-ENG-CONTAINER-17`، و `DOC-ENG-CONTAINER-AGENT` (این فایل).

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## استثناهای اختصاصی

BootstrapException (BootstrapPhase/BootstrapDependency/BootstrapEnvironment)؛ ContainerException (BindingNotFound/BindingCycle/BindingResolution)؛ AutoloaderException (ClassNotFound/ClassMap/Psr4).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

```json
{
  "id": "engine.container",
  "name": "Container",
  "persian_name": "کانتینر",
  "number": 5,
  "layer": 0,
  "phase": 40,
  "group": "kernel",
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

هنگام پیاده‌سازی یا ممیزی کانتینر، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-CONTAINER-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
