# Agent.md — پروفایلر (Profiler)

> **شناسه:** DOC-ENG-PROFILER-AGENT · **جزء:** پروفایلر (Profiler) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** پروفایلر (Profiler)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.profiler`
- **پیشوند DOC:** `DOC-ENG-PROFILER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ProfilerContract`)
- **گروه/لایه/فاز:** debug / 2 / 1080
- **پروفایل/بقا:** dev / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-PROFILER-01`, `DOC-ENG-PROFILER-02`, `DOC-ENG-PROFILER-03`, `DOC-ENG-PROFILER-04`, `DOC-ENG-PROFILER-05`, `DOC-ENG-PROFILER-06`, `DOC-ENG-PROFILER-07`, `DOC-ENG-PROFILER-08`, `DOC-ENG-PROFILER-09`, `DOC-ENG-PROFILER-10`, `DOC-ENG-PROFILER-11`, `DOC-ENG-PROFILER-12`, `DOC-ENG-PROFILER-13`, `DOC-ENG-PROFILER-14`, `DOC-ENG-PROFILER-15`, `DOC-ENG-PROFILER-16`, `DOC-ENG-PROFILER-17`، و `DOC-ENG-PROFILER-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

DebugException (Dump/Profile/Emit).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.profiler` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.profiler",
  "name": "Profiler",
  "persian_name": "پروفایلر",
  "number": 93,
  "layer": 2,
  "phase": 1080,
  "group": "debug",
  "profile": [
    "dev"
  ],
  "survival": "non-vital",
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
