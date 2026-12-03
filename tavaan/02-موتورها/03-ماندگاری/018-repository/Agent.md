# Agent.md — مخزن (Repository)

> **شناسه:** DOC-ENG-REPOSITORY-AGENT · **جزء:** مخزن (Repository) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** مخزن (Repository)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.repository`
- **پیشوند DOC:** `DOC-ENG-REPOSITORY-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\RepositoryContract`)
- **گروه/لایه/فاز:** persistence / 2 / 240
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-REPOSITORY-01`, `DOC-ENG-REPOSITORY-02`, `DOC-ENG-REPOSITORY-03`, `DOC-ENG-REPOSITORY-04`, `DOC-ENG-REPOSITORY-05`, `DOC-ENG-REPOSITORY-06`, `DOC-ENG-REPOSITORY-07`, `DOC-ENG-REPOSITORY-08`, `DOC-ENG-REPOSITORY-09`, `DOC-ENG-REPOSITORY-10`, `DOC-ENG-REPOSITORY-11`, `DOC-ENG-REPOSITORY-12`, `DOC-ENG-REPOSITORY-13`, `DOC-ENG-REPOSITORY-14`, `DOC-ENG-REPOSITORY-15`, `DOC-ENG-REPOSITORY-16`, `DOC-ENG-REPOSITORY-17`، و `DOC-ENG-REPOSITORY-AGENT`.

## وابستگی‌ها

موتور 15 — Query Builder (سازندهٔ کوئری)، موتور 105 — ORM Core (هستهٔ ORM)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.repository` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.repository",
  "name": "Repository",
  "persian_name": "مخزن",
  "number": 18,
  "layer": 2,
  "phase": 240,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.query-builder",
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
