# Agent.md — ULID (ULID)

> **شناسه:** DOC-ENG-ULID-AGENT · **جزء:** ULID (ULID) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** ULID (ULID)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.ulid`
- **پیشوند DOC:** `DOC-ENG-ULID-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\UlidContract`)
- **گروه/لایه/فاز:** utility / 0 / 192
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-ULID-01`, `DOC-ENG-ULID-02`, `DOC-ENG-ULID-03`, `DOC-ENG-ULID-04`, `DOC-ENG-ULID-05`, `DOC-ENG-ULID-06`, `DOC-ENG-ULID-07`, `DOC-ENG-ULID-08`, `DOC-ENG-ULID-09`, `DOC-ENG-ULID-10`, `DOC-ENG-ULID-11`, `DOC-ENG-ULID-12`, `DOC-ENG-ULID-13`, `DOC-ENG-ULID-14`, `DOC-ENG-ULID-15`, `DOC-ENG-ULID-16`, `DOC-ENG-ULID-17`، و `DOC-ENG-ULID-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.ulid` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.ulid",
  "name": "ULID",
  "persian_name": "ULID",
  "number": 120,
  "layer": 0,
  "phase": 192,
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
