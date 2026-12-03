# Agent.md — شناسهٔ یکتا (UUID)

> **شناسه:** DOC-ENG-UUID-AGENT · **جزء:** شناسهٔ یکتا (UUID) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** شناسهٔ یکتا (UUID)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.uuid`
- **پیشوند DOC:** `DOC-ENG-UUID-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\UuidContract`)
- **گروه/لایه/فاز:** utility / 0 / 190
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-UUID-01`, `DOC-ENG-UUID-02`, `DOC-ENG-UUID-03`, `DOC-ENG-UUID-04`, `DOC-ENG-UUID-05`, `DOC-ENG-UUID-06`, `DOC-ENG-UUID-07`, `DOC-ENG-UUID-08`, `DOC-ENG-UUID-09`, `DOC-ENG-UUID-10`, `DOC-ENG-UUID-11`, `DOC-ENG-UUID-12`, `DOC-ENG-UUID-13`, `DOC-ENG-UUID-14`, `DOC-ENG-UUID-15`, `DOC-ENG-UUID-16`, `DOC-ENG-UUID-17`، و `DOC-ENG-UUID-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

UtilityException (String/Array/Number/Date/JSON/XML) — همگی سبک و final.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.uuid` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.uuid",
  "name": "UUID",
  "persian_name": "شناسهٔ یکتا",
  "number": 56,
  "layer": 0,
  "phase": 190,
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
