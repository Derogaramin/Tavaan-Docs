# Agent.md — XML (XML)

> **شناسه:** DOC-ENG-XML-AGENT · **جزء:** XML (XML) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** XML (XML)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.xml`
- **پیشوند DOC:** `DOC-ENG-XML-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\XmlContract`)
- **گروه/لایه/فاز:** utility / 1 / 202
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-XML-01`, `DOC-ENG-XML-02`, `DOC-ENG-XML-03`, `DOC-ENG-XML-04`, `DOC-ENG-XML-05`, `DOC-ENG-XML-06`, `DOC-ENG-XML-07`, `DOC-ENG-XML-08`, `DOC-ENG-XML-09`, `DOC-ENG-XML-10`, `DOC-ENG-XML-11`, `DOC-ENG-XML-12`, `DOC-ENG-XML-13`, `DOC-ENG-XML-14`, `DOC-ENG-XML-15`, `DOC-ENG-XML-16`, `DOC-ENG-XML-17`، و `DOC-ENG-XML-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.xml` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.xml",
  "name": "XML",
  "persian_name": "XML",
  "number": 61,
  "layer": 1,
  "phase": 202,
  "group": "utility",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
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
