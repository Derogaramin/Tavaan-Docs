# Agent.md — تاریخ (Date)

> **شناسه:** DOC-ENG-DATE-AGENT · **جزء:** تاریخ (Date) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** تاریخ (Date)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.date`
- **پیشوند DOC:** `DOC-ENG-DATE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\DateContract`)
- **گروه/لایه/فاز:** utility / 0 / 180
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-DATE-01`, `DOC-ENG-DATE-02`, `DOC-ENG-DATE-03`, `DOC-ENG-DATE-04`, `DOC-ENG-DATE-05`, `DOC-ENG-DATE-06`, `DOC-ENG-DATE-07`, `DOC-ENG-DATE-08`, `DOC-ENG-DATE-09`, `DOC-ENG-DATE-10`, `DOC-ENG-DATE-11`, `DOC-ENG-DATE-12`, `DOC-ENG-DATE-13`, `DOC-ENG-DATE-14`, `DOC-ENG-DATE-15`, `DOC-ENG-DATE-16`, `DOC-ENG-DATE-17`، و `DOC-ENG-DATE-AGENT`.

## وابستگی‌ها

موتور 119 — Clock (ساعت)

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.date` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.date",
  "name": "Date",
  "persian_name": "تاریخ",
  "number": 55,
  "layer": 0,
  "phase": 180,
  "group": "utility",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.clock"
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
