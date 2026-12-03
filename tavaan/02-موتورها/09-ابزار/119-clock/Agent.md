# Agent.md — ساعت (Clock)

> **شناسه:** DOC-ENG-CLOCK-AGENT · **جزء:** ساعت (Clock) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** ساعت (Clock)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.clock`
- **پیشوند DOC:** `DOC-ENG-CLOCK-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ClockContract`)
- **گروه/لایه/فاز:** utility / 0 / 185
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-CLOCK-01`, `DOC-ENG-CLOCK-02`, `DOC-ENG-CLOCK-03`, `DOC-ENG-CLOCK-04`, `DOC-ENG-CLOCK-05`, `DOC-ENG-CLOCK-06`, `DOC-ENG-CLOCK-07`, `DOC-ENG-CLOCK-08`, `DOC-ENG-CLOCK-09`, `DOC-ENG-CLOCK-10`, `DOC-ENG-CLOCK-11`, `DOC-ENG-CLOCK-12`, `DOC-ENG-CLOCK-13`, `DOC-ENG-CLOCK-14`, `DOC-ENG-CLOCK-15`, `DOC-ENG-CLOCK-16`, `DOC-ENG-CLOCK-17`، و `DOC-ENG-CLOCK-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.clock` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.clock",
  "name": "Clock",
  "persian_name": "ساعت",
  "number": 119,
  "layer": 0,
  "phase": 185,
  "group": "utility",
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
