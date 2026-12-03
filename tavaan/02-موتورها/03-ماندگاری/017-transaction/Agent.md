# Agent.md — تراکنش (Transaction)

> **شناسه:** DOC-ENG-TRANSACTION-AGENT · **جزء:** تراکنش (Transaction) · **جنبه:** مکمل ایجنت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

> خلاصهٔ خوانا برای ایجنت از ساختار ممیزی. برای جزئیات به فایل‌های جنبه‌ای مراجعه کنید. ایجنت باید طبق محتوای ثبت‌شده پیاده‌سازی کند، نه طبق تصمیم شخصی.

## شناسایی

- **جزء:** تراکنش (Transaction)
- **نوع:** موتور
- **شناسهٔ مانیفست:** `engine.transaction`
- **پیشوند DOC:** `DOC-ENG-TRANSACTION-`
- **قرارداد:** `EngineContract` (فضاینام `Engine\TransactionContract`)
- **گروه/لایه/فاز:** persistence / 2 / 230
- **پروفایل/بقا:** shared و full / vital

## شناسه‌های جنبه‌ای

`DOC-ENG-TRANSACTION-01`, `DOC-ENG-TRANSACTION-02`, `DOC-ENG-TRANSACTION-03`, `DOC-ENG-TRANSACTION-04`, `DOC-ENG-TRANSACTION-05`, `DOC-ENG-TRANSACTION-06`, `DOC-ENG-TRANSACTION-07`, `DOC-ENG-TRANSACTION-08`, `DOC-ENG-TRANSACTION-09`, `DOC-ENG-TRANSACTION-10`, `DOC-ENG-TRANSACTION-11`, `DOC-ENG-TRANSACTION-12`, `DOC-ENG-TRANSACTION-13`, `DOC-ENG-TRANSACTION-14`, `DOC-ENG-TRANSACTION-15`, `DOC-ENG-TRANSACTION-16`, `DOC-ENG-TRANSACTION-17`، و `DOC-ENG-TRANSACTION-AGENT`.

## وابستگی‌ها

موتور 14 — Database (پایگاه داده)

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

## چک‌لیست پذیرش (خلاصه)

- [ ] قرارداد `EngineContract` پیاده‌سازی شده.
- [ ] چرخهٔ عمر register/boot/shutdown.
- [ ] مانیفست `engine.transaction` موجود.
- [ ] پوشش تست ≥ ۹۰٪.
- [ ] مستقل و قابل‌استخراج.

## مانیفست

```json
{
  "id": "engine.transaction",
  "name": "Transaction",
  "persian_name": "تراکنش",
  "number": 17,
  "layer": 2,
  "phase": 230,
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
