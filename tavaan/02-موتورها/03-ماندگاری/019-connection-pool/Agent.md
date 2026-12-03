# Agent.md — استخر اتصال (Connection Pool)

> **شناسه:** DOC-ENG-CONNECTION-POOL-AGENT · **جزء:** استخر اتصال (Connection Pool) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** استخر اتصال (Connection Pool)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.connection-pool`
- **پیشوند DOC:** `DOC-ENG-CONNECTION-POOL-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\ConnectionPoolContract`)
- **گروه/لایه/فاز:** persistence / 2 / 250
- **پروفایل/بقا:** full / non-vital

## شناسه‌های جنبه‌ای

`DOC-ENG-CONNECTION-POOL-01`, `DOC-ENG-CONNECTION-POOL-02`, `DOC-ENG-CONNECTION-POOL-03`, `DOC-ENG-CONNECTION-POOL-04`, `DOC-ENG-CONNECTION-POOL-05`, `DOC-ENG-CONNECTION-POOL-06`, `DOC-ENG-CONNECTION-POOL-07`, `DOC-ENG-CONNECTION-POOL-08`, `DOC-ENG-CONNECTION-POOL-09`, `DOC-ENG-CONNECTION-POOL-10`, `DOC-ENG-CONNECTION-POOL-11`, `DOC-ENG-CONNECTION-POOL-12`, `DOC-ENG-CONNECTION-POOL-13`, `DOC-ENG-CONNECTION-POOL-14`, `DOC-ENG-CONNECTION-POOL-15`, `DOC-ENG-CONNECTION-POOL-16`, `DOC-ENG-CONNECTION-POOL-17`، و `DOC-ENG-CONNECTION-POOL-AGENT`.

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.connection-pool` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.connection-pool",
  "name": "Connection Pool",
  "persian_name": "استخر اتصال",
  "number": 19,
  "layer": 2,
  "phase": 250,
  "group": "persistence",
  "profile": [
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
