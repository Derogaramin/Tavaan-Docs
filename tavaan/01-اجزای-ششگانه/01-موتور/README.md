# نمای کلی ممیزی — موتور (Engine)

> **شناسه:** DOC-ENG-00 · **جزء:** موتور (Engine) · **جنبه:** نمای کلی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## تعریف

واحد مستقل، خودکفا و تک‌وظیفه در هسته با قرارداد، فراهم‌کننده، تست، مستندات و معیار سنجش اختصاصی.

## قرارداد

`EngineContract` با متدهای کلیدی: `register / boot / shutdown`.

## قواعد سخت

موتورها منطق کسب‌وکار ندارند و فقط یک مسئولیت فنی انجام می‌دهند؛ توابع کمکی هم در قالب موتور تعریف می‌شوند تا هیچ کد بی‌صاحب نباشد.

## نمونه‌ها

AutoloaderEngine، ContainerEngine، RouterEngine، ORM Core

## ساختار ممیزی

این پوشه، 17 جنبهٔ ممیزی عملیاتی برای موتور را در بر می‌گیرد. هر فایل با شناسهٔ یکتای `DOC-ENG-XX` قابل‌ارجاع است و `Agent.md` به‌عنوان مکمل خوانای ماشین در کنار آن قرار دارد.

- [1. هدف و دامنه](01-goal-scope.md) — `DOC-ENG-01`
- [2. مفاهیم کلیدی](02-concepts.md) — `DOC-ENG-02`
- [3. معماری و ساختار](03-architecture.md) — `DOC-ENG-03`
- [4. API عمومی](04-public-api.md) — `DOC-ENG-04`
- [5. رفتار و منطق](05-behavior.md) — `DOC-ENG-05`
- [6. پیکربندی](06-config.md) — `DOC-ENG-06`
- [7. قراردادها](07-contracts.md) — `DOC-ENG-07`
- [8. توسعه‌پذیری](08-extensibility.md) — `DOC-ENG-08`
- [9. امنیت](09-security.md) — `DOC-ENG-09`
- [10. عملکرد](10-performance.md) — `DOC-ENG-10`
- [11. مدیریت خطا](11-error-handling.md) — `DOC-ENG-11`
- [12. تست و اعتبارسنجی](12-testing.md) — `DOC-ENG-12`
- [13. نمونهٔ عملی](13-example.md) — `DOC-ENG-13`
- [14. معیار پذیرش](14-acceptance.md) — `DOC-ENG-14`
- [15. محدودیت‌ها](15-limitations.md) — `DOC-ENG-15`
- [16. منابع و پیوندها](16-references.md) — `DOC-ENG-16`
- [17. خوانای ماشین](17-machine-readable.md) — `DOC-ENG-17`

- [Agent.md (مکمل ایجنت)](Agent.md) — `DOC-ENG-AGENT`
