# Agent.md — مهاجرت (Migration)

> **شناسه:** DOC-ENG-MIGRATION-AGENT · **جزء:** مهاجرت (Migration) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** مهاجرت (Migration)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.migration`
- **پیشوند DOC:** `DOC-ENG-MIGRATION-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\MigrationContract`)
- **گروه/لایه/فاز:** persistence / 2 / 220
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-MIGRATION-01`, `DOC-ENG-MIGRATION-02`, `DOC-ENG-MIGRATION-03`, `DOC-ENG-MIGRATION-04`, `DOC-ENG-MIGRATION-05`, `DOC-ENG-MIGRATION-06`, `DOC-ENG-MIGRATION-07`, `DOC-ENG-MIGRATION-08`, `DOC-ENG-MIGRATION-09`, `DOC-ENG-MIGRATION-10`, `DOC-ENG-MIGRATION-11`, `DOC-ENG-MIGRATION-12`, `DOC-ENG-MIGRATION-13`, `DOC-ENG-MIGRATION-14`, `DOC-ENG-MIGRATION-15`, `DOC-ENG-MIGRATION-16`, `DOC-ENG-MIGRATION-17`، و `DOC-ENG-MIGRATION-AGENT`.

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)، موتور 15 — Query Builder (سازندهٔ کوئری)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.migration` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.migration",
  "name": "Migration",
  "persian_name": "مهاجرت",
  "number": 16,
  "layer": 2,
  "phase": 220,
  "group": "persistence",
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
