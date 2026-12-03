# Agent.md — هستهٔ ORM (ORM Core)

> **شناسه:** DOC-ENG-ORM-CORE-AGENT · **جزء:** هستهٔ ORM (ORM Core) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** هستهٔ ORM (ORM Core)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.orm-core`
- **پیشوند DOC:** `DOC-ENG-ORM-CORE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\OrmCoreContract`)
- **گروه/لایه/فاز:** orm / 2 / 270
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-ORM-CORE-01`, `DOC-ENG-ORM-CORE-02`, `DOC-ENG-ORM-CORE-03`, `DOC-ENG-ORM-CORE-04`, `DOC-ENG-ORM-CORE-05`, `DOC-ENG-ORM-CORE-06`, `DOC-ENG-ORM-CORE-07`, `DOC-ENG-ORM-CORE-08`, `DOC-ENG-ORM-CORE-09`, `DOC-ENG-ORM-CORE-10`, `DOC-ENG-ORM-CORE-11`, `DOC-ENG-ORM-CORE-12`, `DOC-ENG-ORM-CORE-13`, `DOC-ENG-ORM-CORE-14`, `DOC-ENG-ORM-CORE-15`, `DOC-ENG-ORM-CORE-16`, `DOC-ENG-ORM-CORE-17`، و `DOC-ENG-ORM-CORE-AGENT`.

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)، موتور 15 — Query Builder (سازندهٔ کوئری)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.orm-core` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.orm-core",
  "name": "ORM Core",
  "persian_name": "هستهٔ ORM",
  "number": 105,
  "layer": 2,
  "phase": 270,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.database",
    "engine.query-builder"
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
