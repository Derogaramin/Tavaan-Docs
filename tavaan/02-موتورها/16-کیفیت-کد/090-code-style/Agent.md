# Agent.md — سبک کد (Code Style)

> **شناسه:** DOC-ENG-CODE-STYLE-AGENT · **جزء:** سبک کد (Code Style) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** سبک کد (Code Style)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.code-style`
- **پیشوند DOC:** `DOC-ENG-CODE-STYLE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\CodeStyleContract`)
- **گروه/لایه/فاز:** code-quality / 2 / 1050
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-CODE-STYLE-01`, `DOC-ENG-CODE-STYLE-02`, `DOC-ENG-CODE-STYLE-03`, `DOC-ENG-CODE-STYLE-04`, `DOC-ENG-CODE-STYLE-05`, `DOC-ENG-CODE-STYLE-06`, `DOC-ENG-CODE-STYLE-07`, `DOC-ENG-CODE-STYLE-08`, `DOC-ENG-CODE-STYLE-09`, `DOC-ENG-CODE-STYLE-10`, `DOC-ENG-CODE-STYLE-11`, `DOC-ENG-CODE-STYLE-12`, `DOC-ENG-CODE-STYLE-13`, `DOC-ENG-CODE-STYLE-14`, `DOC-ENG-CODE-STYLE-15`, `DOC-ENG-CODE-STYLE-16`, `DOC-ENG-CODE-STYLE-17`، و `DOC-ENG-CODE-STYLE-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

AnalyzerException (Static/Style/Deprecation).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.code-style` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.code-style",
  "name": "Code Style",
  "persian_name": "سبک کد",
  "number": 90,
  "layer": 2,
  "phase": 1050,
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
