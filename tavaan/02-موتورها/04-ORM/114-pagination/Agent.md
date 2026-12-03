# Agent.md — صفحه‌بندی (Pagination)

> **شناسه:** DOC-ENG-PAGINATION-AGENT · **جزء:** صفحه‌بندی (Pagination) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** صفحه‌بندی (Pagination)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.pagination`
- **پیشوند DOC:** `DOC-ENG-PAGINATION-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\PaginationContract`)
- **گروه/لایه/فاز:** orm / 2 / 360
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-PAGINATION-01`, `DOC-ENG-PAGINATION-02`, `DOC-ENG-PAGINATION-03`, `DOC-ENG-PAGINATION-04`, `DOC-ENG-PAGINATION-05`, `DOC-ENG-PAGINATION-06`, `DOC-ENG-PAGINATION-07`, `DOC-ENG-PAGINATION-08`, `DOC-ENG-PAGINATION-09`, `DOC-ENG-PAGINATION-10`, `DOC-ENG-PAGINATION-11`, `DOC-ENG-PAGINATION-12`, `DOC-ENG-PAGINATION-13`, `DOC-ENG-PAGINATION-14`, `DOC-ENG-PAGINATION-15`, `DOC-ENG-PAGINATION-16`, `DOC-ENG-PAGINATION-17`، و `DOC-ENG-PAGINATION-AGENT`.

## وابستگی‌ها

موتور 15 — Query Builder (سازندهٔ کوئری)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.pagination` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.pagination",
  "name": "Pagination",
  "persian_name": "صفحه‌بندی",
  "number": 114,
  "layer": 2,
  "phase": 360,
  "group": "orm",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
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
