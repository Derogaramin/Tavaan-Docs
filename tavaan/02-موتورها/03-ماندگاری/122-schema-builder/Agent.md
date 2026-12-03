# Agent.md — سازندهٔ طرح‌واره (Schema Builder)

> **شناسه:** DOC-ENG-SCHEMA-BUILDER-AGENT · **جزء:** سازندهٔ طرح‌واره (Schema Builder) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** سازندهٔ طرح‌واره (Schema Builder)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.schema-builder`
- **پیشوند DOC:** `DOC-ENG-SCHEMA-BUILDER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\SchemaBuilderContract`)
- **گروه/لایه/فاز:** persistence / 2 / 205
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-SCHEMA-BUILDER-01`, `DOC-ENG-SCHEMA-BUILDER-02`, `DOC-ENG-SCHEMA-BUILDER-03`, `DOC-ENG-SCHEMA-BUILDER-04`, `DOC-ENG-SCHEMA-BUILDER-05`, `DOC-ENG-SCHEMA-BUILDER-06`, `DOC-ENG-SCHEMA-BUILDER-07`, `DOC-ENG-SCHEMA-BUILDER-08`, `DOC-ENG-SCHEMA-BUILDER-09`, `DOC-ENG-SCHEMA-BUILDER-10`, `DOC-ENG-SCHEMA-BUILDER-11`, `DOC-ENG-SCHEMA-BUILDER-12`, `DOC-ENG-SCHEMA-BUILDER-13`, `DOC-ENG-SCHEMA-BUILDER-14`, `DOC-ENG-SCHEMA-BUILDER-15`, `DOC-ENG-SCHEMA-BUILDER-16`, `DOC-ENG-SCHEMA-BUILDER-17`، و `DOC-ENG-SCHEMA-BUILDER-AGENT`.

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.schema-builder` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.schema-builder",
  "name": "Schema Builder",
  "persian_name": "سازندهٔ طرح‌واره",
  "number": 122,
  "layer": 2,
  "phase": 205,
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
