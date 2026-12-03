# Agent.md — سازندهٔ فرم (Form Builder)

> **شناسه:** DOC-ENG-FORM-BUILDER-AGENT · **جزء:** سازندهٔ فرم (Form Builder) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** سازندهٔ فرم (Form Builder)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.form-builder`
- **پیشوند DOC:** `DOC-ENG-FORM-BUILDER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\FormBuilderContract`)
- **گروه/لایه/فاز:** presentation / 2 / 565
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-FORM-BUILDER-01`, `DOC-ENG-FORM-BUILDER-02`, `DOC-ENG-FORM-BUILDER-03`, `DOC-ENG-FORM-BUILDER-04`, `DOC-ENG-FORM-BUILDER-05`, `DOC-ENG-FORM-BUILDER-06`, `DOC-ENG-FORM-BUILDER-07`, `DOC-ENG-FORM-BUILDER-08`, `DOC-ENG-FORM-BUILDER-09`, `DOC-ENG-FORM-BUILDER-10`, `DOC-ENG-FORM-BUILDER-11`, `DOC-ENG-FORM-BUILDER-12`, `DOC-ENG-FORM-BUILDER-13`, `DOC-ENG-FORM-BUILDER-14`, `DOC-ENG-FORM-BUILDER-15`, `DOC-ENG-FORM-BUILDER-16`, `DOC-ENG-FORM-BUILDER-17`، و `DOC-ENG-FORM-BUILDER-AGENT`.

## وابستگی‌ها

موتور 42 — View (نما)، موتور 117 — Validator (اعتبارسنج)

## استثناهای اختصاصی

ViewException (Render/Theme/Asset)؛ RouteException؛ FormException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.form-builder` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.form-builder",
  "name": "Form Builder",
  "persian_name": "سازندهٔ فرم",
  "number": 103,
  "layer": 2,
  "phase": 565,
  "group": "presentation",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.view",
    "engine.validator"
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
