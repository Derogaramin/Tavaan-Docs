# Agent.md — پیش‌بارگذاری (Preload)

> **شناسه:** DOC-ENG-PRELOAD-AGENT · **جزء:** پیش‌بارگذاری (Preload) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** پیش‌بارگذاری (Preload)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.preload`
- **پیشوند DOC:** `DOC-ENG-PRELOAD-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\PreloadContract`)
- **گروه/لایه/فاز:** server / 2 / 740
- **پروفایل/بقا:** full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-PRELOAD-01`, `DOC-ENG-PRELOAD-02`, `DOC-ENG-PRELOAD-03`, `DOC-ENG-PRELOAD-04`, `DOC-ENG-PRELOAD-05`, `DOC-ENG-PRELOAD-06`, `DOC-ENG-PRELOAD-07`, `DOC-ENG-PRELOAD-08`, `DOC-ENG-PRELOAD-09`, `DOC-ENG-PRELOAD-10`, `DOC-ENG-PRELOAD-11`, `DOC-ENG-PRELOAD-12`, `DOC-ENG-PRELOAD-13`, `DOC-ENG-PRELOAD-14`, `DOC-ENG-PRELOAD-15`, `DOC-ENG-PRELOAD-16`, `DOC-ENG-PRELOAD-17`، و `DOC-ENG-PRELOAD-AGENT`.

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

ServerException (Port/Preload/CLI)؛ CliException (CommandNotFound/Execution/Argument).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.preload` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.preload",
  "name": "Preload",
  "persian_name": "پیش‌بارگذاری",
  "number": 75,
  "layer": 2,
  "phase": 740,
  "group": "server",
  "profile": [
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.file"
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
