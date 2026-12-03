# Agent.md — کارخانهٔ Entity (Entity Factory)

> **شناسه:** DOC-ENG-ENTITY-FACTORY-AGENT · **جزء:** کارخانهٔ Entity (Entity Factory) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** کارخانهٔ Entity (Entity Factory)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.entity-factory`
- **پیشوند DOC:** `DOC-ENG-ENTITY-FACTORY-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\EntityFactoryContract`)
- **گروه/لایه/فاز:** orm / 1 / 380
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-ENTITY-FACTORY-01`, `DOC-ENG-ENTITY-FACTORY-02`, `DOC-ENG-ENTITY-FACTORY-03`, `DOC-ENG-ENTITY-FACTORY-04`, `DOC-ENG-ENTITY-FACTORY-05`, `DOC-ENG-ENTITY-FACTORY-06`, `DOC-ENG-ENTITY-FACTORY-07`, `DOC-ENG-ENTITY-FACTORY-08`, `DOC-ENG-ENTITY-FACTORY-09`, `DOC-ENG-ENTITY-FACTORY-10`, `DOC-ENG-ENTITY-FACTORY-11`, `DOC-ENG-ENTITY-FACTORY-12`, `DOC-ENG-ENTITY-FACTORY-13`, `DOC-ENG-ENTITY-FACTORY-14`, `DOC-ENG-ENTITY-FACTORY-15`, `DOC-ENG-ENTITY-FACTORY-16`, `DOC-ENG-ENTITY-FACTORY-17`، و `DOC-ENG-ENTITY-FACTORY-AGENT`.

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.entity-factory` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.entity-factory",
  "name": "Entity Factory",
  "persian_name": "کارخانهٔ Entity",
  "number": 116,
  "layer": 1,
  "phase": 380,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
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
