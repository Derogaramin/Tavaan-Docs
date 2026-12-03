# Agent.md — واحد کار (Unit of Work)

> **شناسه:** DOC-ENG-UNIT-OF-WORK-AGENT · **جزء:** واحد کار (Unit of Work) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** واحد کار (Unit of Work)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.unit-of-work`
- **پیشوند DOC:** `DOC-ENG-UNIT-OF-WORK-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\UnitOfWorkContract`)
- **گروه/لایه/فاز:** orm / 2 / 300
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-UNIT-OF-WORK-01`, `DOC-ENG-UNIT-OF-WORK-02`, `DOC-ENG-UNIT-OF-WORK-03`, `DOC-ENG-UNIT-OF-WORK-04`, `DOC-ENG-UNIT-OF-WORK-05`, `DOC-ENG-UNIT-OF-WORK-06`, `DOC-ENG-UNIT-OF-WORK-07`, `DOC-ENG-UNIT-OF-WORK-08`, `DOC-ENG-UNIT-OF-WORK-09`, `DOC-ENG-UNIT-OF-WORK-10`, `DOC-ENG-UNIT-OF-WORK-11`, `DOC-ENG-UNIT-OF-WORK-12`, `DOC-ENG-UNIT-OF-WORK-13`, `DOC-ENG-UNIT-OF-WORK-14`, `DOC-ENG-UNIT-OF-WORK-15`, `DOC-ENG-UNIT-OF-WORK-16`, `DOC-ENG-UNIT-OF-WORK-17`، و `DOC-ENG-UNIT-OF-WORK-AGENT`.

## وابستگی‌ها

موتور 17 — Transaction (تراکنش)، موتور 107 — Identity Map (نگاشت هویت)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.unit-of-work` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.unit-of-work",
  "name": "Unit of Work",
  "persian_name": "واحد کار",
  "number": 108,
  "layer": 2,
  "phase": 300,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.transaction",
    "engine.identity-map"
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
