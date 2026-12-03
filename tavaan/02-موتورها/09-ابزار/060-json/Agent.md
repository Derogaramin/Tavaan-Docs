# Agent.md — JSON (JSON)

> **شناسه:** DOC-ENG-JSON-AGENT · **جزء:** JSON (JSON) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** JSON (JSON)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.json`
- **پیشوند DOC:** `DOC-ENG-JSON-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\JsonContract`)
- **گروه/لایه/فاز:** utility / 0 / 201
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-JSON-01`, `DOC-ENG-JSON-02`, `DOC-ENG-JSON-03`, `DOC-ENG-JSON-04`, `DOC-ENG-JSON-05`, `DOC-ENG-JSON-06`, `DOC-ENG-JSON-07`, `DOC-ENG-JSON-08`, `DOC-ENG-JSON-09`, `DOC-ENG-JSON-10`, `DOC-ENG-JSON-11`, `DOC-ENG-JSON-12`, `DOC-ENG-JSON-13`, `DOC-ENG-JSON-14`, `DOC-ENG-JSON-15`, `DOC-ENG-JSON-16`, `DOC-ENG-JSON-17`، و `DOC-ENG-JSON-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.json` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.json",
  "name": "JSON",
  "persian_name": "JSON",
  "number": 60,
  "layer": 0,
  "phase": 201,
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
