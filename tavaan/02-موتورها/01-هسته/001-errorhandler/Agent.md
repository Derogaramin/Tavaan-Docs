# Agent.md — مدیریت خطا (ErrorHandler)

> **شناسه:** DOC-ENG-ERRORHANDLER-AGENT · **جزء:** مدیریت خطا (ErrorHandler) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** مدیریت خطا (ErrorHandler)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.errorhandler`
- **پیشوند DOC:** `DOC-ENG-ERRORHANDLER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ErrorhandlerContract`)
- **گروه/لایه/فاز:** kernel / 0 / 0
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-ERRORHANDLER-01`, `DOC-ENG-ERRORHANDLER-02`, `DOC-ENG-ERRORHANDLER-03`, `DOC-ENG-ERRORHANDLER-04`, `DOC-ENG-ERRORHANDLER-05`, `DOC-ENG-ERRORHANDLER-06`, `DOC-ENG-ERRORHANDLER-07`, `DOC-ENG-ERRORHANDLER-08`, `DOC-ENG-ERRORHANDLER-09`, `DOC-ENG-ERRORHANDLER-10`, `DOC-ENG-ERRORHANDLER-11`, `DOC-ENG-ERRORHANDLER-12`, `DOC-ENG-ERRORHANDLER-13`, `DOC-ENG-ERRORHANDLER-14`, `DOC-ENG-ERRORHANDLER-15`, `DOC-ENG-ERRORHANDLER-16`, `DOC-ENG-ERRORHANDLER-17`، و `DOC-ENG-ERRORHANDLER-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

BootstrapException (BootstrapPhase/BootstrapDependency/BootstrapEnvironment)؛ ContainerException (BindingNotFound/BindingCycle/BindingResolution)؛ AutoloaderException (ClassNotFound/ClassMap/Psr4).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.errorhandler` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
