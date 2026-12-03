# Agent.md — کانتینر (Container)

> **شناسه:** DOC-ENG-CONTAINER-AGENT · **جزء:** کانتینر (Container) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** کانتینر (Container)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.container`
- **پیشوند DOC:** `DOC-ENG-CONTAINER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ContainerContract`)
- **گروه/لایه/فاز:** kernel / 0 / 40
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-CONTAINER-01`, `DOC-ENG-CONTAINER-02`, `DOC-ENG-CONTAINER-03`, `DOC-ENG-CONTAINER-04`, `DOC-ENG-CONTAINER-05`, `DOC-ENG-CONTAINER-06`, `DOC-ENG-CONTAINER-07`, `DOC-ENG-CONTAINER-08`, `DOC-ENG-CONTAINER-09`, `DOC-ENG-CONTAINER-10`, `DOC-ENG-CONTAINER-11`, `DOC-ENG-CONTAINER-12`, `DOC-ENG-CONTAINER-13`, `DOC-ENG-CONTAINER-14`, `DOC-ENG-CONTAINER-15`, `DOC-ENG-CONTAINER-16`, `DOC-ENG-CONTAINER-17`، و `DOC-ENG-CONTAINER-AGENT`.

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## استثناهای اختصاصی

BootstrapException (BootstrapPhase/BootstrapDependency/BootstrapEnvironment)؛ ContainerException (BindingNotFound/BindingCycle/BindingResolution)؛ AutoloaderException (ClassNotFound/ClassMap/Psr4).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.container` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
