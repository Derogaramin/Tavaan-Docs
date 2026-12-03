# Agent.md — مدیر رابطه (Relationship Manager)

> **شناسه:** DOC-ENG-RELATIONSHIP-MANAGER-AGENT · **جزء:** مدیر رابطه (Relationship Manager) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** مدیر رابطه (Relationship Manager)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.relationship-manager`
- **پیشوند DOC:** `DOC-ENG-RELATIONSHIP-MANAGER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\RelationshipManagerContract`)
- **گروه/لایه/فاز:** orm / 2 / 310
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-RELATIONSHIP-MANAGER-01`, `DOC-ENG-RELATIONSHIP-MANAGER-02`, `DOC-ENG-RELATIONSHIP-MANAGER-03`, `DOC-ENG-RELATIONSHIP-MANAGER-04`, `DOC-ENG-RELATIONSHIP-MANAGER-05`, `DOC-ENG-RELATIONSHIP-MANAGER-06`, `DOC-ENG-RELATIONSHIP-MANAGER-07`, `DOC-ENG-RELATIONSHIP-MANAGER-08`, `DOC-ENG-RELATIONSHIP-MANAGER-09`, `DOC-ENG-RELATIONSHIP-MANAGER-10`, `DOC-ENG-RELATIONSHIP-MANAGER-11`, `DOC-ENG-RELATIONSHIP-MANAGER-12`, `DOC-ENG-RELATIONSHIP-MANAGER-13`, `DOC-ENG-RELATIONSHIP-MANAGER-14`, `DOC-ENG-RELATIONSHIP-MANAGER-15`, `DOC-ENG-RELATIONSHIP-MANAGER-16`, `DOC-ENG-RELATIONSHIP-MANAGER-17`، و `DOC-ENG-RELATIONSHIP-MANAGER-AGENT`.

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.relationship-manager` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.relationship-manager",
  "name": "Relationship Manager",
  "persian_name": "مدیر رابطه",
  "number": 109,
  "layer": 2,
  "phase": 310,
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
