# Agent.md — آرایه (Array)

> **شناسه:** DOC-ENG-ARRAY-AGENT · **جزء:** آرایه (Array) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** آرایه (Array)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.array`
- **پیشوند DOC:** `DOC-ENG-ARRAY-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ArrayContract`)
- **گروه/لایه/فاز:** utility / 0 / 160
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-ARRAY-01`, `DOC-ENG-ARRAY-02`, `DOC-ENG-ARRAY-03`, `DOC-ENG-ARRAY-04`, `DOC-ENG-ARRAY-05`, `DOC-ENG-ARRAY-06`, `DOC-ENG-ARRAY-07`, `DOC-ENG-ARRAY-08`, `DOC-ENG-ARRAY-09`, `DOC-ENG-ARRAY-10`, `DOC-ENG-ARRAY-11`, `DOC-ENG-ARRAY-12`, `DOC-ENG-ARRAY-13`, `DOC-ENG-ARRAY-14`, `DOC-ENG-ARRAY-15`, `DOC-ENG-ARRAY-16`, `DOC-ENG-ARRAY-17`، و `DOC-ENG-ARRAY-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.array` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.array",
  "name": "Array",
  "persian_name": "آرایه",
  "number": 53,
  "layer": 0,
  "phase": 160,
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
