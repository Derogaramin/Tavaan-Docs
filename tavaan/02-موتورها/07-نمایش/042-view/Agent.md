# Agent.md — نما (View)

> **شناسه:** DOC-ENG-VIEW-AGENT · **جزء:** نما (View) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** نما (View)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.view`
- **پیشوند DOC:** `DOC-ENG-VIEW-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ViewContract`)
- **گروه/لایه/فاز:** presentation / 2 / 540
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-VIEW-01`, `DOC-ENG-VIEW-02`, `DOC-ENG-VIEW-03`, `DOC-ENG-VIEW-04`, `DOC-ENG-VIEW-05`, `DOC-ENG-VIEW-06`, `DOC-ENG-VIEW-07`, `DOC-ENG-VIEW-08`, `DOC-ENG-VIEW-09`, `DOC-ENG-VIEW-10`, `DOC-ENG-VIEW-11`, `DOC-ENG-VIEW-12`, `DOC-ENG-VIEW-13`, `DOC-ENG-VIEW-14`, `DOC-ENG-VIEW-15`, `DOC-ENG-VIEW-16`, `DOC-ENG-VIEW-17`، و `DOC-ENG-VIEW-AGENT`.

## وابستگی‌ها

موتور 99 — Template Compiler (کامپایلر قالب)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.view` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.view",
  "name": "View",
  "persian_name": "نما",
  "number": 42,
  "layer": 2,
  "phase": 540,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.template-compiler"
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
