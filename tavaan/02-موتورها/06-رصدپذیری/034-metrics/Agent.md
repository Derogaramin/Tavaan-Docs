# Agent.md — معیارها (Metrics)

> **شناسه:** DOC-ENG-METRICS-AGENT · **جزء:** معیارها (Metrics) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** معیارها (Metrics)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.metrics`
- **پیشوند DOC:** `DOC-ENG-METRICS-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\MetricsContract`)
- **گروه/لایه/فاز:** observability / 2 / 460
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-METRICS-01`, `DOC-ENG-METRICS-02`, `DOC-ENG-METRICS-03`, `DOC-ENG-METRICS-04`, `DOC-ENG-METRICS-05`, `DOC-ENG-METRICS-06`, `DOC-ENG-METRICS-07`, `DOC-ENG-METRICS-08`, `DOC-ENG-METRICS-09`, `DOC-ENG-METRICS-10`, `DOC-ENG-METRICS-11`, `DOC-ENG-METRICS-12`, `DOC-ENG-METRICS-13`, `DOC-ENG-METRICS-14`, `DOC-ENG-METRICS-15`, `DOC-ENG-METRICS-16`, `DOC-ENG-METRICS-17`، و `DOC-ENG-METRICS-AGENT`.

## وابستگی‌ها

موتور 62 — Cache (کش)

## استثناهای اختصاصی

InfrastructureException (Logger/Cache/Queue) زمانی که خود زیرساخت شکست می‌خورد.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.metrics` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.metrics",
  "name": "Metrics",
  "persian_name": "معیارها",
  "number": 34,
  "layer": 2,
  "phase": 460,
  "group": "observability",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
  "depends_on": [
    "engine.cache"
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
