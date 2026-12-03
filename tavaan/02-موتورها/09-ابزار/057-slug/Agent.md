# Agent.md — اسلاگ (Slug)

> **شناسه:** DOC-ENG-SLUG-AGENT · **جزء:** اسلاگ (Slug) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** اسلاگ (Slug)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.slug`
- **پیشوند DOC:** `DOC-ENG-SLUG-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\SlugContract`)
- **گروه/لایه/فاز:** utility / 1 / 195
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-SLUG-01`, `DOC-ENG-SLUG-02`, `DOC-ENG-SLUG-03`, `DOC-ENG-SLUG-04`, `DOC-ENG-SLUG-05`, `DOC-ENG-SLUG-06`, `DOC-ENG-SLUG-07`, `DOC-ENG-SLUG-08`, `DOC-ENG-SLUG-09`, `DOC-ENG-SLUG-10`, `DOC-ENG-SLUG-11`, `DOC-ENG-SLUG-12`, `DOC-ENG-SLUG-13`, `DOC-ENG-SLUG-14`, `DOC-ENG-SLUG-15`, `DOC-ENG-SLUG-16`, `DOC-ENG-SLUG-17`، و `DOC-ENG-SLUG-AGENT`.

## وابستگی‌ها

موتور 52 — String (رشته)

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.slug` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.slug",
  "name": "Slug",
  "persian_name": "اسلاگ",
  "number": 57,
  "layer": 1,
  "phase": 195,
  "group": "utility",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.string"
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
