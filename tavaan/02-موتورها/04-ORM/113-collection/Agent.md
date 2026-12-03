# Agent.md — مجموعه (Collection)

> **شناسه:** DOC-ENG-COLLECTION-AGENT · **جزء:** مجموعه (Collection) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** مجموعه (Collection)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.collection`
- **پیشوند DOC:** `DOC-ENG-COLLECTION-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\CollectionContract`)
- **گروه/لایه/فاز:** orm / 0 / 350
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-COLLECTION-01`, `DOC-ENG-COLLECTION-02`, `DOC-ENG-COLLECTION-03`, `DOC-ENG-COLLECTION-04`, `DOC-ENG-COLLECTION-05`, `DOC-ENG-COLLECTION-06`, `DOC-ENG-COLLECTION-07`, `DOC-ENG-COLLECTION-08`, `DOC-ENG-COLLECTION-09`, `DOC-ENG-COLLECTION-10`, `DOC-ENG-COLLECTION-11`, `DOC-ENG-COLLECTION-12`, `DOC-ENG-COLLECTION-13`, `DOC-ENG-COLLECTION-14`, `DOC-ENG-COLLECTION-15`, `DOC-ENG-COLLECTION-16`, `DOC-ENG-COLLECTION-17`، و `DOC-ENG-COLLECTION-AGENT`.

## وابستگی‌ها

بدون وابستگی (لایهٔ ۰).

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.collection` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.collection",
  "name": "Collection",
  "persian_name": "مجموعه",
  "number": 113,
  "layer": 0,
  "phase": 350,
  "group": "orm",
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
