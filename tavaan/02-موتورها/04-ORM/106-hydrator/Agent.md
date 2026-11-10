# Agent.md — هیدراتور (Hydrator)

> **شناسه:** DOC-ENG-HYDRATOR-AGENT · **جزء:** هیدراتور (Hydrator) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> این فایل، خلاصهٔ خوانا برای ایجنت از ساختار ممیزی هیدراتور است. برای جزئیات Humanized به فایل‌های جنبه‌ای مراجعه کنید.

## شناسایی

- **جزء:** هیدراتور (Hydrator)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.hydrator`
- **پیشوند شناسهٔ DOC:** `DOC-ENG-HYDRATOR-`
- **قرارداد:** `EngineContract`
- **گروه:** orm · **لایه:** 2 · **پروفایل:** ['shared', 'full']

## شناسه‌های جنبه‌ای

`DOC-ENG-HYDRATOR-01`, `DOC-ENG-HYDRATOR-02`, `DOC-ENG-HYDRATOR-03`, `DOC-ENG-HYDRATOR-04`, `DOC-ENG-HYDRATOR-05`, `DOC-ENG-HYDRATOR-06`, `DOC-ENG-HYDRATOR-07`, `DOC-ENG-HYDRATOR-08`, `DOC-ENG-HYDRATOR-09`, `DOC-ENG-HYDRATOR-10`, `DOC-ENG-HYDRATOR-11`, `DOC-ENG-HYDRATOR-12`, `DOC-ENG-HYDRATOR-13`, `DOC-ENG-HYDRATOR-14`, `DOC-ENG-HYDRATOR-15`, `DOC-ENG-HYDRATOR-16`, `DOC-ENG-HYDRATOR-17`، و `DOC-ENG-HYDRATOR-AGENT` (این فایل).

## وابستگی‌ها

موتور 105 — ORM Core (هستهٔ ORM)

## استثناهای اختصاصی

ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping).

## چک‌لیست پذیرش (خلاصه)

چک‌لیست پذیرش: قرارداد EngineContract ✓، مانیفست ✓، استثناهای اختصاصی ✓، تست با پوشش ✓، ارزیابی امنیتی ✓، و مستندات با DOC ID ✓.

## مانیفست ماشین‌خوان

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

هنگام پیاده‌سازی یا ممیزی هیدراتور، ایجنت باید هر ۱۷ جنبه را به‌ترتیب بررسی کند، خروجی را با شناسهٔ `DOC-ENG-HYDRATOR-XX` برچسب‌گذاری کند، و چک‌لیست پذیرش را پیش از ادغام تأیید کند. این پوشه مستقل است و قابلیت استخراج به مخزن اختصاصی دارد.
