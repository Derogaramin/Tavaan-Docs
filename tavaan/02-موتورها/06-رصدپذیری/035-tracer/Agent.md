# Agent.md — ردیاب (Tracer)

> **شناسه:** DOC-ENG-TRACER-AGENT · **جزء:** ردیاب (Tracer) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** ردیاب (Tracer)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.tracer`
- **پیشوند DOC:** `DOC-ENG-TRACER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\TracerContract`)
- **گروه/لایه/فاز:** observability / 2 / 470
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-TRACER-01`, `DOC-ENG-TRACER-02`, `DOC-ENG-TRACER-03`, `DOC-ENG-TRACER-04`, `DOC-ENG-TRACER-05`, `DOC-ENG-TRACER-06`, `DOC-ENG-TRACER-07`, `DOC-ENG-TRACER-08`, `DOC-ENG-TRACER-09`, `DOC-ENG-TRACER-10`, `DOC-ENG-TRACER-11`, `DOC-ENG-TRACER-12`, `DOC-ENG-TRACER-13`, `DOC-ENG-TRACER-14`, `DOC-ENG-TRACER-15`, `DOC-ENG-TRACER-16`, `DOC-ENG-TRACER-17`، و `DOC-ENG-TRACER-AGENT`.

## وابستگی‌ها

موتور 33 — Logger (ثبت‌گر)

## استثناهای اختصاصی

InfrastructureException (Logger/Cache/Queue) زمانی که خود زیرساخت شکست می‌خورد.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.tracer` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.tracer",
  "name": "Tracer",
  "persian_name": "ردیاب",
  "number": 35,
  "layer": 2,
  "phase": 470,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.logger"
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
