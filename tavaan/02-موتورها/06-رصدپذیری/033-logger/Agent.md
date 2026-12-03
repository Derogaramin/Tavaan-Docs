# Agent.md — ثبت‌گر (Logger)

> **شناسه:** DOC-ENG-LOGGER-AGENT · **جزء:** ثبت‌گر (Logger) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** ثبت‌گر (Logger)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.logger`
- **پیشوند DOC:** `DOC-ENG-LOGGER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\LoggerContract`)
- **گروه/لایه/فاز:** observability / 1 / 450
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-LOGGER-01`, `DOC-ENG-LOGGER-02`, `DOC-ENG-LOGGER-03`, `DOC-ENG-LOGGER-04`, `DOC-ENG-LOGGER-05`, `DOC-ENG-LOGGER-06`, `DOC-ENG-LOGGER-07`, `DOC-ENG-LOGGER-08`, `DOC-ENG-LOGGER-09`, `DOC-ENG-LOGGER-10`, `DOC-ENG-LOGGER-11`, `DOC-ENG-LOGGER-12`, `DOC-ENG-LOGGER-13`, `DOC-ENG-LOGGER-14`, `DOC-ENG-LOGGER-15`, `DOC-ENG-LOGGER-16`, `DOC-ENG-LOGGER-17`، و `DOC-ENG-LOGGER-AGENT`.

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

InfrastructureException (Logger/Cache/Queue) زمانی که خود زیرساخت شکست می‌خورد.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.logger` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.logger",
  "name": "Logger",
  "persian_name": "ثبت‌گر",
  "number": 33,
  "layer": 1,
  "phase": 450,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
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
