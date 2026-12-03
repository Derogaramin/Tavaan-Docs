# Agent.md — دادهٔ اولیه (Seeder)

> **شناسه:** DOC-ENG-SEEDER-AGENT · **جزء:** دادهٔ اولیه (Seeder) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** دادهٔ اولیه (Seeder)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.seeder`
- **پیشوند DOC:** `DOC-ENG-SEEDER-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\SeederContract`)
- **گروه/لایه/فاز:** persistence / 2 / 260
- **پروفایل/بقا:** shared و full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-SEEDER-01`, `DOC-ENG-SEEDER-02`, `DOC-ENG-SEEDER-03`, `DOC-ENG-SEEDER-04`, `DOC-ENG-SEEDER-05`, `DOC-ENG-SEEDER-06`, `DOC-ENG-SEEDER-07`, `DOC-ENG-SEEDER-08`, `DOC-ENG-SEEDER-09`, `DOC-ENG-SEEDER-10`, `DOC-ENG-SEEDER-11`, `DOC-ENG-SEEDER-12`, `DOC-ENG-SEEDER-13`, `DOC-ENG-SEEDER-14`, `DOC-ENG-SEEDER-15`, `DOC-ENG-SEEDER-16`, `DOC-ENG-SEEDER-17`، و `DOC-ENG-SEEDER-AGENT`.

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.seeder` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.seeder",
  "name": "Seeder",
  "persian_name": "دادهٔ اولیه",
  "number": 20,
  "layer": 2,
  "phase": 260,
  "group": "persistence",
  "profile": [
    "shared",
    "full"
  ],
  "survival": "non-vital",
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
