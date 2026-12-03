# 4. API عمومی — سرویس تجارت الکترونیک

> **شناسه:** DOC-SRV-E-COMMERCE-04 · **جزء:** سرویس تجارت الکترونیک (E-commerce Service) · **جنبه:** API عمومی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

رابط عمومی (Public API) این سرویس را با امضای دقیق PHP 8.4 قطعی می‌کند تا فراخواننده دقیقاً بداند چه متدهایی موجودند.

## رابط رسمی

قرارداد رسمی `ECommerceContract` در فضاینام `Service\ECommerceContract` قرار می‌گیرد:

```php
<?php
declare(strict_types=1);

namespace Service;

interface ECommerceContract
{
    public function register(): void;
    public function resolve(string $key): mixed;
    public function isAvailable(): bool;
    public function shutdown(): void;
}
```

## متدها

| متد | امضا | بازگشت | استثنا |
|---|---|---|---|
| register | `register(): void` | void | `EngineStateException` |
| boot | `boot(): void` | void | `EngineStateException` |
| shutdown | `shutdown(): void` | void | — |
| isHealthy | `isHealthy(): bool` | bool | — |

> برای سرویس‌ها: `resolve()` استثنای `Service\ServiceException` می‌دهد و `isAvailable()` وضعیت آماده‌بودن را برمی‌گرداند.

## قواعد نام‌گذاری

۱. متدهای قرارداد با فعل شروع می‌شوند (register, boot, resolve, is...).
۲. نوع‌دهی کامل (strict types) الزامی است.
۳. هیچ متد public خارج از قرارداد نباشد.

## پایداری API

- این قرارداد نسخه‌بندی می‌شود (جنبهٔ ۰۷).
- افزودن متد مجاز است؛ حذف یا تغییر امضا breaking است و نیاز به ADR دارد.
- رفتار متدها در جنبهٔ ۰۵ قطعی شده است.

## نمونهٔ فراخوانی

```php
<?php
declare(strict_types=1);

use Service\ECommerceContract;

/** @var Service\ECommerceContract $obj */
$obj->register();
$obj->boot();
if ($obj->isHealthy()) {
    // عملیات اصلی طبق مسئولیت
}
$obj->shutdown();
```

## چک‌لیست پذیرش

- [ ] رابط PHP با امضای دقیق نوشته شده.
- [ ] هر متد پارامتر/بازگشت/استثنای مشخص دارد.
- [ ] قواعد نام‌گذاری رعایت شده.
- [ ] پایداری API تعریف شده.
