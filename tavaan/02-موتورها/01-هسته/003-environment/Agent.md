# Agent.md — محیط (Environment)

> **شناسه:** DOC-ENG-ENVIRONMENT-AGENT · **جزء:** محیط (Environment) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** محیط (Environment)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.environment`
- **پیشوند DOC:** `DOC-ENG-ENVIRONMENT-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\EnvironmentContract`)
- **گروه/لایه/فاز:** kernel / 0 / 20
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-ENVIRONMENT-01`, `DOC-ENG-ENVIRONMENT-02`, `DOC-ENG-ENVIRONMENT-03`, `DOC-ENG-ENVIRONMENT-04`, `DOC-ENG-ENVIRONMENT-05`, `DOC-ENG-ENVIRONMENT-06`, `DOC-ENG-ENVIRONMENT-07`, `DOC-ENG-ENVIRONMENT-08`, `DOC-ENG-ENVIRONMENT-09`, `DOC-ENG-ENVIRONMENT-10`, `DOC-ENG-ENVIRONMENT-11`, `DOC-ENG-ENVIRONMENT-12`, `DOC-ENG-ENVIRONMENT-13`, `DOC-ENG-ENVIRONMENT-14`, `DOC-ENG-ENVIRONMENT-15`, `DOC-ENG-ENVIRONMENT-16`, `DOC-ENG-ENVIRONMENT-17`، و `DOC-ENG-ENVIRONMENT-AGENT`.

## وابستگی‌ها

موتور 1 — ErrorHandler (مدیریت خطا)

## استثناهای اختصاصی

BootstrapException (BootstrapPhase/BootstrapDependency/BootstrapEnvironment)؛ ContainerException (BindingNotFound/BindingCycle/BindingResolution)؛ AutoloaderException (ClassNotFound/ClassMap/Psr4).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.environment` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
