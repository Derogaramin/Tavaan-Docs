# Agent.md — تحلیل‌گر ایستا (Static Analyzer)

> **شناسه:** DOC-ENG-STATIC-ANALYZER-AGENT · **جزء:** تحلیل‌گر ایستا (Static Analyzer) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** تحلیل‌گر ایستا (Static Analyzer)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.static-analyzer`
- **پیشوند DOC:** `DOC-ENG-STATIC-ANALYZER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\StaticAnalyzerContract`)
- **گروه/لایه/فاز:** code-quality / 2 / 1040
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-STATIC-ANALYZER-01`, `DOC-ENG-STATIC-ANALYZER-02`, `DOC-ENG-STATIC-ANALYZER-03`, `DOC-ENG-STATIC-ANALYZER-04`, `DOC-ENG-STATIC-ANALYZER-05`, `DOC-ENG-STATIC-ANALYZER-06`, `DOC-ENG-STATIC-ANALYZER-07`, `DOC-ENG-STATIC-ANALYZER-08`, `DOC-ENG-STATIC-ANALYZER-09`, `DOC-ENG-STATIC-ANALYZER-10`, `DOC-ENG-STATIC-ANALYZER-11`, `DOC-ENG-STATIC-ANALYZER-12`, `DOC-ENG-STATIC-ANALYZER-13`, `DOC-ENG-STATIC-ANALYZER-14`, `DOC-ENG-STATIC-ANALYZER-15`, `DOC-ENG-STATIC-ANALYZER-16`, `DOC-ENG-STATIC-ANALYZER-17`، و `DOC-ENG-STATIC-ANALYZER-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

AnalyzerException (Static/Style/Deprecation).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.static-analyzer` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.static-analyzer",
  "name": "Static Analyzer",
  "persian_name": "تحلیل‌گر ایستا",
  "number": 89,
  "layer": 2,
  "phase": 1040,
  "group": "code-quality",
  "profile": [
    "shared",
    "full"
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
