# Agent.md — ترجمه (Translation)

> **شناسه:** DOC-ENG-TRANSLATION-AGENT · **جزء:** ترجمه (Translation) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** ترجمه (Translation)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.translation`
- **پیشوند DOC:** `DOC-ENG-TRANSLATION-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\TranslationContract`)
- **گروه/لایه/فاز:** localization / 1 / 1110
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-TRANSLATION-01`, `DOC-ENG-TRANSLATION-02`, `DOC-ENG-TRANSLATION-03`, `DOC-ENG-TRANSLATION-04`, `DOC-ENG-TRANSLATION-05`, `DOC-ENG-TRANSLATION-06`, `DOC-ENG-TRANSLATION-07`, `DOC-ENG-TRANSLATION-08`, `DOC-ENG-TRANSLATION-09`, `DOC-ENG-TRANSLATION-10`, `DOC-ENG-TRANSLATION-11`, `DOC-ENG-TRANSLATION-12`, `DOC-ENG-TRANSLATION-13`, `DOC-ENG-TRANSLATION-14`, `DOC-ENG-TRANSLATION-15`, `DOC-ENG-TRANSLATION-16`, `DOC-ENG-TRANSLATION-17`، و `DOC-ENG-TRANSLATION-AGENT`.

## وابستگی‌ها

موتور 6 — File (فایل)

## استثناهای اختصاصی

LocalizationException (Locale/Translation/MissingKey).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.translation` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.translation",
  "name": "Translation",
  "persian_name": "ترجمه",
  "number": 96,
  "layer": 1,
  "phase": 1110,
  "group": "localization",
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
