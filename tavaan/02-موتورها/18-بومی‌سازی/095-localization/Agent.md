# Agent.md — بومی‌سازی (Localization)

> **شناسه:** DOC-ENG-LOCALIZATION-AGENT · **جزء:** بومی‌سازی (Localization) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** بومی‌سازی (Localization)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.localization`
- **پیشوند DOC:** `DOC-ENG-LOCALIZATION-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\LocalizationContract`)
- **گروه/لایه/فاز:** localization / 1 / 1100
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-LOCALIZATION-01`, `DOC-ENG-LOCALIZATION-02`, `DOC-ENG-LOCALIZATION-03`, `DOC-ENG-LOCALIZATION-04`, `DOC-ENG-LOCALIZATION-05`, `DOC-ENG-LOCALIZATION-06`, `DOC-ENG-LOCALIZATION-07`, `DOC-ENG-LOCALIZATION-08`, `DOC-ENG-LOCALIZATION-09`, `DOC-ENG-LOCALIZATION-10`, `DOC-ENG-LOCALIZATION-11`, `DOC-ENG-LOCALIZATION-12`, `DOC-ENG-LOCALIZATION-13`, `DOC-ENG-LOCALIZATION-14`, `DOC-ENG-LOCALIZATION-15`, `DOC-ENG-LOCALIZATION-16`, `DOC-ENG-LOCALIZATION-17`، و `DOC-ENG-LOCALIZATION-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

LocalizationException (Locale/Translation/MissingKey).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.localization` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.localization",
  "name": "Localization",
  "persian_name": "بومی‌سازی",
  "number": 95,
  "layer": 1,
  "phase": 1100,
  "group": "localization",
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
