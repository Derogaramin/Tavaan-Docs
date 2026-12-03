# Agent.md — کامپایلر قالب (Template Compiler)

> **شناسه:** DOC-ENG-TEMPLATE-COMPILER-AGENT · **جزء:** کامپایلر قالب (Template Compiler) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** کامپایلر قالب (Template Compiler)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.template-compiler`
- **پیشوند DOC:** `DOC-ENG-TEMPLATE-COMPILER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\TemplateCompilerContract`)
- **گروه/لایه/فاز:** template / 2 / 1140
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-TEMPLATE-COMPILER-01`, `DOC-ENG-TEMPLATE-COMPILER-02`, `DOC-ENG-TEMPLATE-COMPILER-03`, `DOC-ENG-TEMPLATE-COMPILER-04`, `DOC-ENG-TEMPLATE-COMPILER-05`, `DOC-ENG-TEMPLATE-COMPILER-06`, `DOC-ENG-TEMPLATE-COMPILER-07`, `DOC-ENG-TEMPLATE-COMPILER-08`, `DOC-ENG-TEMPLATE-COMPILER-09`, `DOC-ENG-TEMPLATE-COMPILER-10`, `DOC-ENG-TEMPLATE-COMPILER-11`, `DOC-ENG-TEMPLATE-COMPILER-12`, `DOC-ENG-TEMPLATE-COMPILER-13`, `DOC-ENG-TEMPLATE-COMPILER-14`, `DOC-ENG-TEMPLATE-COMPILER-15`, `DOC-ENG-TEMPLATE-COMPILER-16`, `DOC-ENG-TEMPLATE-COMPILER-17`، و `DOC-ENG-TEMPLATE-COMPILER-AGENT`.

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

TemplateException (Compile/Partial/Inheritance).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.template-compiler` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.template-compiler",
  "name": "Template Compiler",
  "persian_name": "کامپایلر قالب",
  "number": 99,
  "layer": 2,
  "phase": 1140,
  "group": "template",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.file"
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
