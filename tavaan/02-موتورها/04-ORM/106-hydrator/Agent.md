# Agent.md — هیدراتور (Hydrator)

> **شناسه:** DOC-ENG-HYDRATOR-AGENT · **جزء:** هیدراتور (Hydrator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** هیدراتور (Hydrator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.hydrator`
- **پیشوند DOC:** `DOC-ENG-HYDRATOR-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\HydratorContract`)
- **گروه/لایه/فاز:** orm / 2 / 280
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-HYDRATOR-01`, `DOC-ENG-HYDRATOR-02`, `DOC-ENG-HYDRATOR-03`, `DOC-ENG-HYDRATOR-04`, `DOC-ENG-HYDRATOR-05`, `DOC-ENG-HYDRATOR-06`, `DOC-ENG-HYDRATOR-07`, `DOC-ENG-HYDRATOR-08`, `DOC-ENG-HYDRATOR-09`, `DOC-ENG-HYDRATOR-10`, `DOC-ENG-HYDRATOR-11`, `DOC-ENG-HYDRATOR-12`, `DOC-ENG-HYDRATOR-13`, `DOC-ENG-HYDRATOR-14`, `DOC-ENG-HYDRATOR-15`, `DOC-ENG-HYDRATOR-16`, `DOC-ENG-HYDRATOR-17`، و `DOC-ENG-HYDRATOR-AGENT`.

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.hydrator` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.hydrator",
  "name": "Hydrator",
  "persian_name": "هیدراتور",
  "number": 106,
  "layer": 2,
  "phase": 280,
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
