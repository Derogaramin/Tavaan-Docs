# Agent.md — عدد (Number)

> **شناسه:** DOC-ENG-NUMBER-AGENT · **جزء:** عدد (Number) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** عدد (Number)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.number`
- **پیشوند DOC:** `DOC-ENG-NUMBER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\NumberContract`)
- **گروه/لایه/فاز:** utility / 0 / 170
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-NUMBER-01`, `DOC-ENG-NUMBER-02`, `DOC-ENG-NUMBER-03`, `DOC-ENG-NUMBER-04`, `DOC-ENG-NUMBER-05`, `DOC-ENG-NUMBER-06`, `DOC-ENG-NUMBER-07`, `DOC-ENG-NUMBER-08`, `DOC-ENG-NUMBER-09`, `DOC-ENG-NUMBER-10`, `DOC-ENG-NUMBER-11`, `DOC-ENG-NUMBER-12`, `DOC-ENG-NUMBER-13`, `DOC-ENG-NUMBER-14`, `DOC-ENG-NUMBER-15`, `DOC-ENG-NUMBER-16`, `DOC-ENG-NUMBER-17`، و `DOC-ENG-NUMBER-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.number` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.number",
  "name": "Number",
  "persian_name": "عدد",
  "number": 54,
  "layer": 0,
  "phase": 170,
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
