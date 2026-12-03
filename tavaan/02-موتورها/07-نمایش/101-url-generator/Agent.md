# Agent.md — تولیدکنندهٔ URL (URL Generator)

> **شناسه:** DOC-ENG-URL-GENERATOR-AGENT · **جزء:** تولیدکنندهٔ URL (URL Generator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** تولیدکنندهٔ URL (URL Generator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.url-generator`
- **پیشوند DOC:** `DOC-ENG-URL-GENERATOR-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\UrlGeneratorContract`)
- **گروه/لایه/فاز:** presentation / 2 / 535
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-URL-GENERATOR-01`, `DOC-ENG-URL-GENERATOR-02`, `DOC-ENG-URL-GENERATOR-03`, `DOC-ENG-URL-GENERATOR-04`, `DOC-ENG-URL-GENERATOR-05`, `DOC-ENG-URL-GENERATOR-06`, `DOC-ENG-URL-GENERATOR-07`, `DOC-ENG-URL-GENERATOR-08`, `DOC-ENG-URL-GENERATOR-09`, `DOC-ENG-URL-GENERATOR-10`, `DOC-ENG-URL-GENERATOR-11`, `DOC-ENG-URL-GENERATOR-12`, `DOC-ENG-URL-GENERATOR-13`, `DOC-ENG-URL-GENERATOR-14`, `DOC-ENG-URL-GENERATOR-15`, `DOC-ENG-URL-GENERATOR-16`, `DOC-ENG-URL-GENERATOR-17`، و `DOC-ENG-URL-GENERATOR-AGENT`.

## وابستگی‌ها

موتور 41 — Router (مسیریاب)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.url-generator` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.url-generator",
  "name": "URL Generator",
  "persian_name": "تولیدکنندهٔ URL",
  "number": 101,
  "layer": 2,
  "phase": 535,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.router"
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
