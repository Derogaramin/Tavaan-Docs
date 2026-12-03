# Agent.md — کمکی قالب (Template Helper)

> **شناسه:** DOC-ENG-TEMPLATE-HELPER-AGENT · **جزء:** کمکی قالب (Template Helper) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** کمکی قالب (Template Helper)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.template-helper`
- **پیشوند DOC:** `DOC-ENG-TEMPLATE-HELPER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\TemplateHelperContract`)
- **گروه/لایه/فاز:** template / 2 / 1150
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-TEMPLATE-HELPER-01`, `DOC-ENG-TEMPLATE-HELPER-02`, `DOC-ENG-TEMPLATE-HELPER-03`, `DOC-ENG-TEMPLATE-HELPER-04`, `DOC-ENG-TEMPLATE-HELPER-05`, `DOC-ENG-TEMPLATE-HELPER-06`, `DOC-ENG-TEMPLATE-HELPER-07`, `DOC-ENG-TEMPLATE-HELPER-08`, `DOC-ENG-TEMPLATE-HELPER-09`, `DOC-ENG-TEMPLATE-HELPER-10`, `DOC-ENG-TEMPLATE-HELPER-11`, `DOC-ENG-TEMPLATE-HELPER-12`, `DOC-ENG-TEMPLATE-HELPER-13`, `DOC-ENG-TEMPLATE-HELPER-14`, `DOC-ENG-TEMPLATE-HELPER-15`, `DOC-ENG-TEMPLATE-HELPER-16`, `DOC-ENG-TEMPLATE-HELPER-17`، و `DOC-ENG-TEMPLATE-HELPER-AGENT`.

## وابستگی‌ها

موتور 42 — View (نما)

## استثناهای اختصاصی

TemplateException (Compile/Partial/Inheritance).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.template-helper` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.template-helper",
  "name": "Template Helper",
  "persian_name": "کمکی قالب",
  "number": 100,
  "layer": 2,
  "phase": 1150,
  "group": "template",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.view"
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
