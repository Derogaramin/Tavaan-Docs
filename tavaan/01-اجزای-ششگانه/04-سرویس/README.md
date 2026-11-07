# نمای کلی ممیزی — سرویس (Service)

> **شناسه:** DOC-SRV-00 · **جزء:** سرویس (Service) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

فراهم کردن یک خدمت مشترک بین ماژول‌ها و پل ارتباطی بین آن‌ها.

## قرارداد

`ServiceContract` با متدهای کلیدی: `گسترش‌دهندهٔ قرارداد دامنه‌ای مشخص (مانند PaymentContract، IdentityContract)`.

## قواعد سخت

مستقل از ماژول مصرف‌کننده؛ باید حداقل دو پیاده‌سازی جایگزین داشته باشد یا دلیل «تک‌پیاده‌سازی» ثبت شود.

## نمونه‌ها

Identity، PersianDate، Payment، SMS، Notification، Search، Localization، Cache، Storage، Mail، PDF، Media Library

## ساختار ممیزی

این پوشه، 17 جنبهٔ ممیزی عملیاتی برای سرویس را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-SRV-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-SRV-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-SRV-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-SRV-03`
- [4. API عمومی](04-public-api.md) — `DOC-SRV-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-SRV-05`
- [6. پیکربندی](06-config.md) — `DOC-SRV-06`
- [7. قراردادها](07-contracts.md) — `DOC-SRV-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-SRV-08`
- [9. امنیت](09-security.md) — `DOC-SRV-09`
- [10. عملکرد](10-performance.md) — `DOC-SRV-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-SRV-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-SRV-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-SRV-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-SRV-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-SRV-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-SRV-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-SRV-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-SRV-AGENT`
