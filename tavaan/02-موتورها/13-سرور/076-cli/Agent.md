# Agent.md — خط فرمان (CLI)

> **شناسه:** DOC-ENG-CLI-AGENT · **جزء:** خط فرمان (CLI) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** خط فرمان (CLI)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.cli`
- **پیشوند DOC:** `DOC-ENG-CLI-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\CliContract`)
- **گروه/لایه/فاز:** server / 2 / 750
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-CLI-01`, `DOC-ENG-CLI-02`, `DOC-ENG-CLI-03`, `DOC-ENG-CLI-04`, `DOC-ENG-CLI-05`, `DOC-ENG-CLI-06`, `DOC-ENG-CLI-07`, `DOC-ENG-CLI-08`, `DOC-ENG-CLI-09`, `DOC-ENG-CLI-10`, `DOC-ENG-CLI-11`, `DOC-ENG-CLI-12`, `DOC-ENG-CLI-13`, `DOC-ENG-CLI-14`, `DOC-ENG-CLI-15`, `DOC-ENG-CLI-16`, `DOC-ENG-CLI-17`، و `DOC-ENG-CLI-AGENT`.

## وابستگی‌ها

موتور 5 — Container (کانتینر)

## استثناهای اختصاصی

ServerException (Port/Preload/CLI)؛ CliException (CommandNotFound/Execution/Argument).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.cli` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.cli",
  "name": "CLI",
  "persian_name": "خط فرمان",
  "number": 76,
  "layer": 2,
  "phase": 750,
  "group": "server",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.container"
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
