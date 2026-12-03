# Agent.md — URL (URL)

> **شناسه:** DOC-ENG-URL-AGENT · **جزء:** URL (URL) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** URL (URL)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.url`
- **پیشوند DOC:** `DOC-ENG-URL-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\UrlContract`)
- **گروه/لایه/فاز:** utility / 1 / 198
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-URL-01`, `DOC-ENG-URL-02`, `DOC-ENG-URL-03`, `DOC-ENG-URL-04`, `DOC-ENG-URL-05`, `DOC-ENG-URL-06`, `DOC-ENG-URL-07`, `DOC-ENG-URL-08`, `DOC-ENG-URL-09`, `DOC-ENG-URL-10`, `DOC-ENG-URL-11`, `DOC-ENG-URL-12`, `DOC-ENG-URL-13`, `DOC-ENG-URL-14`, `DOC-ENG-URL-15`, `DOC-ENG-URL-16`, `DOC-ENG-URL-17`، و `DOC-ENG-URL-AGENT`.

## وابستگی‌ها

موتور 52 — String (رشته)

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.url` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.url",
  "name": "URL",
  "persian_name": "URL",
  "number": 58,
  "layer": 1,
  "phase": 198,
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
