# دستورات CLI

## دستورات پایه (CLI engine ۷۶)

`install`، `enable`/`disable`، `migrate`/`rollback`، `health`، `security:scan`، `manifest:validate`، `layer:check`، `event:trace` (حالت توسعه)، `debug:profile` (حالت توسعه)، `quality:analyze` (جایگزین PHPStan)، `quality:fix` (جایگزین PHP CS Fixer)، `test:run` (جایگزین PHPUnit)، `api:docs`، `admin:generate`، `media:optimize`.

## دستور استقرار (Deployment engine ۱۲۴)

`deploy` — اجرای جریان: `quality:analyze → test:run → build → stage → release` با rollback خودکار.

## جداسازی دستورات (ADR-006)

Deployment فقط دستور `deploy` را اضافه می‌کند و `test:run`/`quality:analyze` از CLI به ارث برده و در جریان deploy فراخوانی می‌شوند، تا دوگانگی دستور پدید نیاید.

---

*مستندات Tavaan — نسخهٔ ۱.۰*

## الزامات و قواعد (انواع اجرایی)

1. هر نوع اجرایی (HTTP/CLI/Worker) باید چرخهٔ عمر مشخص داشته باشد.
2. هیچ منطق دامنه‌ای نباید در لایهٔ اجرایی باشد.
3. تبدیل بین انواع اجرایی باید از طریق قرارداد مشترک ممکن باشد.
4. دستورات CLI باید قابل‌کشف و دارای راهنما باشند.

## چک‌لیست پذیرش

- [ ] چرخهٔ عمر هر نوع اجرایی مستند شده.
- [ ] مرز لایهٔ اجرایی رعایت شده.
- [ ] دستورات CLI دارای help هستند.

## ارجاعات متقابل

انواع اجرایی و بقا: [۰۸-پایداری-و-بازیابی](../08-پایداری-و-بازیابی/00-فهرست.md)


---

> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)
