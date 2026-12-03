# Agent.md — نگاشت هویت (Identity Map)

> **شناسه:** DOC-ENG-IDENTITY-MAP-AGENT · **جزء:** نگاشت هویت (Identity Map) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** نگاشت هویت (Identity Map)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.identity-map`
- **پیشوند DOC:** `DOC-ENG-IDENTITY-MAP-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\IdentityMapContract`)
- **گروه/لایه/فاز:** orm / 2 / 290
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-IDENTITY-MAP-01`, `DOC-ENG-IDENTITY-MAP-02`, `DOC-ENG-IDENTITY-MAP-03`, `DOC-ENG-IDENTITY-MAP-04`, `DOC-ENG-IDENTITY-MAP-05`, `DOC-ENG-IDENTITY-MAP-06`, `DOC-ENG-IDENTITY-MAP-07`, `DOC-ENG-IDENTITY-MAP-08`, `DOC-ENG-IDENTITY-MAP-09`, `DOC-ENG-IDENTITY-MAP-10`, `DOC-ENG-IDENTITY-MAP-11`, `DOC-ENG-IDENTITY-MAP-12`, `DOC-ENG-IDENTITY-MAP-13`, `DOC-ENG-IDENTITY-MAP-14`, `DOC-ENG-IDENTITY-MAP-15`, `DOC-ENG-IDENTITY-MAP-16`, `DOC-ENG-IDENTITY-MAP-17`، و `DOC-ENG-IDENTITY-MAP-AGENT`.

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.identity-map` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.identity-map",
  "name": "Identity Map",
  "persian_name": "نگاشت هویت",
  "number": 107,
  "layer": 2,
  "phase": 290,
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
