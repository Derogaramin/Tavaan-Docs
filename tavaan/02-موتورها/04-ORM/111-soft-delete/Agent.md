# Agent.md — حذف نرم (Soft Delete)

> **شناسه:** DOC-ENG-SOFT-DELETE-AGENT · **جزء:** حذف نرم (Soft Delete) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** حذف نرم (Soft Delete)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.soft-delete`
- **پیشوند DOC:** `DOC-ENG-SOFT-DELETE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\SoftDeleteContract`)
- **گروه/لایه/فاز:** orm / 2 / 330
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-SOFT-DELETE-01`, `DOC-ENG-SOFT-DELETE-02`, `DOC-ENG-SOFT-DELETE-03`, `DOC-ENG-SOFT-DELETE-04`, `DOC-ENG-SOFT-DELETE-05`, `DOC-ENG-SOFT-DELETE-06`, `DOC-ENG-SOFT-DELETE-07`, `DOC-ENG-SOFT-DELETE-08`, `DOC-ENG-SOFT-DELETE-09`, `DOC-ENG-SOFT-DELETE-10`, `DOC-ENG-SOFT-DELETE-11`, `DOC-ENG-SOFT-DELETE-12`, `DOC-ENG-SOFT-DELETE-13`, `DOC-ENG-SOFT-DELETE-14`, `DOC-ENG-SOFT-DELETE-15`, `DOC-ENG-SOFT-DELETE-16`, `DOC-ENG-SOFT-DELETE-17`، و `DOC-ENG-SOFT-DELETE-AGENT`.

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.soft-delete` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.soft-delete",
  "name": "Soft Delete",
  "persian_name": "حذف نرم",
  "number": 111,
  "layer": 2,
  "phase": 330,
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
