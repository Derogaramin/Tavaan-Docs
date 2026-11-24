# دستورات CLI

## دستورات پایه (CLI engine ۷۶)

`install`، `enable`/`disable`، `migrate`/`rollback`، `health`، `security:scan`، `manifest:validate`، `layer:check`، `event:trace` (حالت توسعه)، `debug:profile` (حالت توسعه)، `quality:analyze` (جایگزین PHPStan)، `quality:fix` (جایگزین PHP CS Fixer)، `test:run` (جایگزین PHPUnit)، `api:docs`، `admin:generate`، `media:optimize`.

## دستور استقرار (Deployment engine ۱۲۴)

`deploy` — اجرای جریان: `quality:analyze → test:run → build → stage → release` با rollback خودکار.

## جداسازی دستورات (ADR-006)

Deployment فقط دستور `deploy` را اضافه می‌کند و `test:run`/`quality:analyze` از CLI به ارث برده و در جریان deploy فراخوانی می‌شوند، تا دوگانگی دستور پدید نیاید.

---

*مستندات Tavaan — نسخهٔ ۱.۰*


---

> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)
