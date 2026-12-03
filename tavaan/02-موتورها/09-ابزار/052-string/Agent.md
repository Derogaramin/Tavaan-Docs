# Agent.md — رشته (String)

> **شناسه:** DOC-ENG-STRING-AGENT · **جزء:** رشته (String) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** رشته (String)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.string`
- **پیشوند DOC:** `DOC-ENG-STRING-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\StringContract`)
- **گروه/لایه/فاز:** utility / 0 / 150
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-STRING-01`, `DOC-ENG-STRING-02`, `DOC-ENG-STRING-03`, `DOC-ENG-STRING-04`, `DOC-ENG-STRING-05`, `DOC-ENG-STRING-06`, `DOC-ENG-STRING-07`, `DOC-ENG-STRING-08`, `DOC-ENG-STRING-09`, `DOC-ENG-STRING-10`, `DOC-ENG-STRING-11`, `DOC-ENG-STRING-12`, `DOC-ENG-STRING-13`, `DOC-ENG-STRING-14`, `DOC-ENG-STRING-15`, `DOC-ENG-STRING-16`, `DOC-ENG-STRING-17`، و `DOC-ENG-STRING-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.string` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.string",
  "name": "String",
  "persian_name": "رشته",
  "number": 52,
  "layer": 0,
  "phase": 150,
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
