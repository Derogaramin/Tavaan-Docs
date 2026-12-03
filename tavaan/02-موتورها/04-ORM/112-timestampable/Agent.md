# Agent.md — زمان‌سنج (Timestampable)

> **شناسه:** DOC-ENG-TIMESTAMPABLE-AGENT · **جزء:** زمان‌سنج (Timestampable) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** زمان‌سنج (Timestampable)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.timestampable`
- **پیشوند DOC:** `DOC-ENG-TIMESTAMPABLE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\TimestampableContract`)
- **گروه/لایه/فاز:** orm / 2 / 340
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-TIMESTAMPABLE-01`, `DOC-ENG-TIMESTAMPABLE-02`, `DOC-ENG-TIMESTAMPABLE-03`, `DOC-ENG-TIMESTAMPABLE-04`, `DOC-ENG-TIMESTAMPABLE-05`, `DOC-ENG-TIMESTAMPABLE-06`, `DOC-ENG-TIMESTAMPABLE-07`, `DOC-ENG-TIMESTAMPABLE-08`, `DOC-ENG-TIMESTAMPABLE-09`, `DOC-ENG-TIMESTAMPABLE-10`, `DOC-ENG-TIMESTAMPABLE-11`, `DOC-ENG-TIMESTAMPABLE-12`, `DOC-ENG-TIMESTAMPABLE-13`, `DOC-ENG-TIMESTAMPABLE-14`, `DOC-ENG-TIMESTAMPABLE-15`, `DOC-ENG-TIMESTAMPABLE-16`, `DOC-ENG-TIMESTAMPABLE-17`، و `DOC-ENG-TIMESTAMPABLE-AGENT`.

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.timestampable` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.timestampable",
  "name": "Timestampable",
  "persian_name": "زمان‌سنج",
  "number": 112,
  "layer": 2,
  "phase": 340,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.orm-core"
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
