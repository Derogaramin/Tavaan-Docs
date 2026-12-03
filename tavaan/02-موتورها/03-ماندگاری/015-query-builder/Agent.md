# Agent.md — سازندهٔ کوئری (Query Builder)

> **شناسه:** DOC-ENG-QUERY-BUILDER-AGENT · **جزء:** سازندهٔ کوئری (Query Builder) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** سازندهٔ کوئری (Query Builder)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.query-builder`
- **پیشوند DOC:** `DOC-ENG-QUERY-BUILDER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\QueryBuilderContract`)
- **گروه/لایه/فاز:** persistence / 2 / 210
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-QUERY-BUILDER-01`, `DOC-ENG-QUERY-BUILDER-02`, `DOC-ENG-QUERY-BUILDER-03`, `DOC-ENG-QUERY-BUILDER-04`, `DOC-ENG-QUERY-BUILDER-05`, `DOC-ENG-QUERY-BUILDER-06`, `DOC-ENG-QUERY-BUILDER-07`, `DOC-ENG-QUERY-BUILDER-08`, `DOC-ENG-QUERY-BUILDER-09`, `DOC-ENG-QUERY-BUILDER-10`, `DOC-ENG-QUERY-BUILDER-11`, `DOC-ENG-QUERY-BUILDER-12`, `DOC-ENG-QUERY-BUILDER-13`, `DOC-ENG-QUERY-BUILDER-14`, `DOC-ENG-QUERY-BUILDER-15`, `DOC-ENG-QUERY-BUILDER-16`, `DOC-ENG-QUERY-BUILDER-17`، و `DOC-ENG-QUERY-BUILDER-AGENT`.

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.query-builder` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.query-builder",
  "name": "Query Builder",
  "persian_name": "سازندهٔ کوئری",
  "number": 15,
  "layer": 2,
  "phase": 210,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.database"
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
