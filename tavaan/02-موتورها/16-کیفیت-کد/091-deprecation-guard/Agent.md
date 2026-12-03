# Agent.md — محافظ منسوخی (Deprecation Guard)

> **شناسه:** DOC-ENG-DEPRECATION-GUARD-AGENT · **جزء:** محافظ منسوخی (Deprecation Guard) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** محافظ منسوخی (Deprecation Guard)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.deprecation-guard`
- **پیشوند DOC:** `DOC-ENG-DEPRECATION-GUARD-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\DeprecationGuardContract`)
- **گروه/لایه/فاز:** code-quality / 2 / 1060
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-DEPRECATION-GUARD-01`, `DOC-ENG-DEPRECATION-GUARD-02`, `DOC-ENG-DEPRECATION-GUARD-03`, `DOC-ENG-DEPRECATION-GUARD-04`, `DOC-ENG-DEPRECATION-GUARD-05`, `DOC-ENG-DEPRECATION-GUARD-06`, `DOC-ENG-DEPRECATION-GUARD-07`, `DOC-ENG-DEPRECATION-GUARD-08`, `DOC-ENG-DEPRECATION-GUARD-09`, `DOC-ENG-DEPRECATION-GUARD-10`, `DOC-ENG-DEPRECATION-GUARD-11`, `DOC-ENG-DEPRECATION-GUARD-12`, `DOC-ENG-DEPRECATION-GUARD-13`, `DOC-ENG-DEPRECATION-GUARD-14`, `DOC-ENG-DEPRECATION-GUARD-15`, `DOC-ENG-DEPRECATION-GUARD-16`, `DOC-ENG-DEPRECATION-GUARD-17`، و `DOC-ENG-DEPRECATION-GUARD-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

AnalyzerException (Static/Style/Deprecation).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.deprecation-guard` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.deprecation-guard",
  "name": "Deprecation Guard",
  "persian_name": "محافظ منسوخی",
  "number": 91,
  "layer": 2,
  "phase": 1060,
  "group": "code-quality",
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
