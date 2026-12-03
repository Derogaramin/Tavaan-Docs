# 13. نمونهٔ عملی — سرویس تجارت الکترونیک

> **شناسه:** DOC-SRV-E-COMMERCE-13 · **جزء:** سرویس تجارت الکترونیک (E-commerce Service) · **جنبه:** نمونهٔ عملی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

یک مثال کامل end-to-end از استفادهٔ این سرویس ارائه می‌دهد تا پیاده‌ساز و ایجنت الگوی قطعی داشته باشند.

## پیش‌نیازها

۱. PHP 8.4 با strict types.
۲. کانتینر تزریق وابستگی (یا حل دستی وابستگی‌ها).
۳. پیکربندی طبق جنبهٔ ۰۶.

## سناریو

پشتیبانی تخصصی از ماژول Shop و سایر ماژول‌های تجاری: مدیریت موجودی کالا، سبد خرید، فرآیند تسویه، سفارش‌ها و صورت‌حساب‌ها و یکپارچه‌سازی با Persian Payment. پیچیده‌کردن خود ماژول‌ها… در این سناریو، یک فراخواننده این سرویس را ثبت، راه‌اندازی و استفاده می‌کند.

## کد کامل

```php
<?php
declare(strict_types=1);

use Service\ECommerceContract;

// ۱) ساخت و تزریق وابستگی‌ها (از طریق قراردادشان)
/** @var ECommerceContract $obj */
$obj = new \Service\DefaultE-commerceServiceImplementation(
    $config['service.e-commerce'] ?? [],
    $container,
);

// ۲) چرخهٔ عمر
$obj->register();
$obj->boot();

// ۳) استفاده (فقط در حالت Booted)
try {
    if ($obj->isHealthy()) {
        // عملیات اصلی طبق مسئولیت
        // $result = $obj->...();
    }
} catch (\Service\E-commerceServiceException $e) {
    // مدیریت خطا طبق جنبهٔ ۱۱
} finally {
    $obj->shutdown();
}
```

## خروجی مورد انتظار

- پس از `boot()`: `isHealthy()` === true.
- در صورت ورودی نامعتبر: استثنا با کد `E_E-COMMERCE_003`.
- پس از `shutdown()`: حالت Shutdown؛ فراخوانی متد قرارداد استثنا می‌دهد.

## سناریوهای جایگزین

۱. خرابی وابستگی: استثنای `E_E-COMMERCE_004`.
۲. swappable: انتخاب پیاده‌سازی جایگزین از پیکربندی.

## چک‌لیست پذیرش

- [ ] مثال end-to-end اجرایی است.
- [ ] چرخهٔ عمر کامل نشان داده شده.
- [ ] مدیریت خطا در مثال هست.
- [ ] خروجی مورد انتظار قطعی است.
