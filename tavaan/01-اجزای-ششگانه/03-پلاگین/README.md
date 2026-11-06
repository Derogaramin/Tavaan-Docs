# نمای کلی ممیزی — پلاگین (Plugin)

> **شناسه:** DOC-PLG-00 · **جزء:** پلاگین (Plugin) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

افزودن یک قابلیت مشخص به یک یا چند ماژول، بدون وابستگی سخت.

## قرارداد

`PluginContract` با متدهای کلیدی: `install / enable / disable / uninstall / hooks / events / settings / permissions`.

## قواعد سخت

باید بدون ماژول میزبان هم قابل نصب باشد (اما بدون ماژول فعال نیست) و نباید مستقیماً به جداول ماژول میزبان بنویسد.

## نمونه‌ها

Category، Comment، Tag، SEO، Rating، Wishlist، Newsletter، Social Share

## ساختار ممیزی

این پوشه، 17 جنبهٔ ممیزی عملیاتی برای پلاگین را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-PLG-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-PLG-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-PLG-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-PLG-03`
- [4. API عمومی](04-public-api.md) — `DOC-PLG-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-PLG-05`
- [6. پیکربندی](06-config.md) — `DOC-PLG-06`
- [7. قراردادها](07-contracts.md) — `DOC-PLG-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-PLG-08`
- [9. امنیت](09-security.md) — `DOC-PLG-09`
- [10. عملکرد](10-performance.md) — `DOC-PLG-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-PLG-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-PLG-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-PLG-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-PLG-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-PLG-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-PLG-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-PLG-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-PLG-AGENT`
