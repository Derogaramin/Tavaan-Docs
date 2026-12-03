# Agent.md — ریاضی (Math)

> **شناسه:** DOC-ENG-MATH-AGENT · **جزء:** ریاضی (Math) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** ریاضی (Math)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.math`
- **پیشوند DOC:** `DOC-ENG-MATH-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\MathContract`)
- **گروه/لایه/فاز:** utility / 0 / 199
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-MATH-01`, `DOC-ENG-MATH-02`, `DOC-ENG-MATH-03`, `DOC-ENG-MATH-04`, `DOC-ENG-MATH-05`, `DOC-ENG-MATH-06`, `DOC-ENG-MATH-07`, `DOC-ENG-MATH-08`, `DOC-ENG-MATH-09`, `DOC-ENG-MATH-10`, `DOC-ENG-MATH-11`, `DOC-ENG-MATH-12`, `DOC-ENG-MATH-13`, `DOC-ENG-MATH-14`, `DOC-ENG-MATH-15`, `DOC-ENG-MATH-16`, `DOC-ENG-MATH-17`، و `DOC-ENG-MATH-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.math` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.math",
  "name": "Math",
  "persian_name": "ریاضی",
  "number": 59,
  "layer": 0,
  "phase": 199,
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
