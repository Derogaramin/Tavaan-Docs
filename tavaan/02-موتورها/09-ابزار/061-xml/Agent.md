# Agent.md — XML (XML)

> **شناسه:** DOC-ENG-XML-AGENT · **جزء:** XML (XML) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی XML است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** XML (XML)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.xml`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-XML-`
- **قرارداد:** `EngineContract`
- **گروه:** utility · **لایه:** 1 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-XML-01`, `DOC-ENG-XML-02`, `DOC-ENG-XML-03`, `DOC-ENG-XML-04`, `DOC-ENG-XML-05`, `DOC-ENG-XML-06`, `DOC-ENG-XML-07`, `DOC-ENG-XML-08`, `DOC-ENG-XML-09`, `DOC-ENG-XML-10`, `DOC-ENG-XML-11`, `DOC-ENG-XML-12`, `DOC-ENG-XML-13`, `DOC-ENG-XML-14`, `DOC-ENG-XML-15`, `DOC-ENG-XML-16`, `DOC-ENG-XML-17`، و `DOC-ENG-XML-AGENT` (این فایل).

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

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

هنگام پیاده‌سازی یا ممیزی XML، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-XML-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
