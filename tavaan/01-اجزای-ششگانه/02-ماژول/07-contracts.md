# 7. قراردادها — 0102

> **شناسه:** DOC-TYPE-0102-07 · **جزء:** 0102 (0102) · **جنبه:** قراردادها
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

قرارداد رسمی و جانبی این قالب نوع را با امضای PHP و نسخه‌بندی قطعی می‌کند.

## قرارداد رسمی

```php
<?php
declare(strict_types=1);

namespace Engine;

interface 0102Contract extends EngineContract
{
    public function register(): void;
    public function boot(): void;
    public function shutdown(): void;
    public function isHealthy(): bool;
}
```

## توضیح قرارداد

`ModuleContract` با متدهای کلیدی: `install / enable / disable / uninstall / migrate / rollback / routes / services / events / permissions`.

## متدهای قرارداد (مشخصات)

هر متد قرارداد باید این مشخصات را داشته باشد:
۱. **پیش‌شرط**: چه حالتی لازم است (مثلاً state==Booted).
۲. **پس‌شرط**: چه تضمینی پس از اجرا.
۳. **استثنا**: در چه شرایطی کدام استثنا.
۴. **ایدیومپتنسی**: آیا فراخوانی مجدد امن است.

| متد | پیش‌شرط | پس‌شرط | استثنا |
|---|---|---|---|
| register | — | حالت Registered | EngineStateException |
| boot | Registered | حالت Booted | EngineStateException |
| shutdown | Booted | حالت Shutdown | — |

## قراردادهای جانبی

در صورت نیاز به segregation بیشتر (Interface Segregation)، قراردادهای کوچک‌تر (read-only, write-only) باید در همان فضاینام تعریف شوند و در این فایل فهرست گردند.

## نسخه‌بندی قرارداد

- نسخهٔ قرارداد در مانیفست (جنبهٔ ۱۷) ثبت می‌شود.
- تغییر breaking نیازمند ADR و نسخهٔ جدید است.
- پیاده‌سازی‌های جایگزین (swappable) باید همان نسخهٔ قرارداد را ارضا کنند.

## swappable

- swappable: `n/a` (موتورها) / min_implementations: `2` (سرویس‌ها).
- در صورت swappable=true، حداقل دو پیاده‌سازی باید موجود باشد.

## چک‌لیست پذیرش

- [ ] قرارداد رسمی PHP نوشته شده.
- [ ] هر متد پیش/پس‌شرط و استثنای مشخص دارد.
- [ ] قراردادهای جانبی فهرست شده.
- [ ] نسخه‌بندی تعریف شده.
