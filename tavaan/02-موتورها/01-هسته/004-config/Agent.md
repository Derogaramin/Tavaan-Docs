# Agent.md — پیکربندی (Config)

> **شناسه:** DOC-ENG-CONFIG-AGENT · **جزء:** پیکربندی (Config) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** پیکربندی (Config)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.config`
- **پیشوند DOC:** `DOC-ENG-CONFIG-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ConfigContract`)
- **گروه/لایه/فاز:** kernel / 1 / 30
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-CONFIG-01`, `DOC-ENG-CONFIG-02`, `DOC-ENG-CONFIG-03`, `DOC-ENG-CONFIG-04`, `DOC-ENG-CONFIG-05`, `DOC-ENG-CONFIG-06`, `DOC-ENG-CONFIG-07`, `DOC-ENG-CONFIG-08`, `DOC-ENG-CONFIG-09`, `DOC-ENG-CONFIG-10`, `DOC-ENG-CONFIG-11`, `DOC-ENG-CONFIG-12`, `DOC-ENG-CONFIG-13`, `DOC-ENG-CONFIG-14`, `DOC-ENG-CONFIG-15`, `DOC-ENG-CONFIG-16`, `DOC-ENG-CONFIG-17`، و `DOC-ENG-CONFIG-AGENT`.

## وابستگی‌ها

موتور 3 — Environment (محیط)

## استثناهای اختصاصی

BootstrapException (BootstrapPhase/BootstrapDependency/BootstrapEnvironment)؛ ContainerException (BindingNotFound/BindingCycle/BindingResolution)؛ AutoloaderException (ClassNotFound/ClassMap/Psr4).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.config` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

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

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
