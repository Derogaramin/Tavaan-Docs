# Agent.md — پایگاه داده (Database)

> **شناسه:** DOC-ENG-DATABASE-AGENT · **جزء:** پایگاه داده (Database) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** پایگاه داده (Database)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.database`
- **پیشوند DOC:** `DOC-ENG-DATABASE-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\DatabaseContract`)
- **گروه/لایه/فاز:** persistence / 2 / 200
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-DATABASE-01`, `DOC-ENG-DATABASE-02`, `DOC-ENG-DATABASE-03`, `DOC-ENG-DATABASE-04`, `DOC-ENG-DATABASE-05`, `DOC-ENG-DATABASE-06`, `DOC-ENG-DATABASE-07`, `DOC-ENG-DATABASE-08`, `DOC-ENG-DATABASE-09`, `DOC-ENG-DATABASE-10`, `DOC-ENG-DATABASE-11`, `DOC-ENG-DATABASE-12`, `DOC-ENG-DATABASE-13`, `DOC-ENG-DATABASE-14`, `DOC-ENG-DATABASE-15`, `DOC-ENG-DATABASE-16`, `DOC-ENG-DATABASE-17`، و `DOC-ENG-DATABASE-AGENT`.

## وابستگی‌ها

موتور 4 — Config (پیکربندی)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.database` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.database",
  "name": "Database",
  "persian_name": "پایگاه داده",
  "number": 14,
  "layer": 2,
  "phase": 200,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "vital",
  "depends_on": [
    "engine.config"
  ],
  "swappable": true
}
```

## رفتار انتظاری از ایجنت

۱. پوشه را به‌ترتیب از README تا ۱۷ بخواند.
۲. قرارداد رسمی `EngineContract` را با امضای دقیق پیاده‌سازی کند.
۳. رفتار را طبق جنبهٔ ۰۵ (نه تفسیر شخصی) پیاده کند.
۴. خطاها را طبق جنبهٔ ۱۱ پیاده کند.
۵. چک‌لیست جنبهٔ ۱۴ را پیش از ادغام تأیید کند.
۶. هیچ تصمیم خارج از مستند نگیرد؛ در صورت نقص، ابتدا مستند تکمیل شود.
