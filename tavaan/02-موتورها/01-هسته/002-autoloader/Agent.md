# Agent.md — بارگذار خودکار (Autoloader)

> **شناسه:** DOC-ENG-AUTOLOADER-AGENT · **جزء:** بارگذار خودکار (Autoloader) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** بارگذار خودکار (Autoloader)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.autoloader`
- **پیشوند DOC:** `DOC-ENG-AUTOLOADER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\AutoloaderContract`)
- **گروه/لایه/فاز:** kernel / 0 / 10
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-AUTOLOADER-01`, `DOC-ENG-AUTOLOADER-02`, `DOC-ENG-AUTOLOADER-03`, `DOC-ENG-AUTOLOADER-04`, `DOC-ENG-AUTOLOADER-05`, `DOC-ENG-AUTOLOADER-06`, `DOC-ENG-AUTOLOADER-07`, `DOC-ENG-AUTOLOADER-08`, `DOC-ENG-AUTOLOADER-09`, `DOC-ENG-AUTOLOADER-10`, `DOC-ENG-AUTOLOADER-11`, `DOC-ENG-AUTOLOADER-12`, `DOC-ENG-AUTOLOADER-13`, `DOC-ENG-AUTOLOADER-14`, `DOC-ENG-AUTOLOADER-15`, `DOC-ENG-AUTOLOADER-16`, `DOC-ENG-AUTOLOADER-17`، و `DOC-ENG-AUTOLOADER-AGENT`.

## وابستگی‌ها

موتور 1 — ErrorHandler (مدیریت خطا)

## استثناهای اختصاصی

BootstrapException (BootstrapPhase/BootstrapDependency/BootstrapEnvironment)؛ ContainerException (BindingNotFound/BindingCycle/BindingResolution)؛ AutoloaderException (ClassNotFound/ClassMap/Psr4).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.autoloader` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
