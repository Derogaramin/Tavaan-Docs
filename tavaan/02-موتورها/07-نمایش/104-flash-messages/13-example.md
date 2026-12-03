# 13. نمونهٔ عملی — پیام‌های یک‌بارمصرف

> **شناسه:** DOC-ENG-FLASH-MESSAGES-13 · **جزء:** پیام‌های یک‌بارمصرف (Flash Messages) · **جنبه:** نمونهٔ عملی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

یک مثال کامل end-to-end از استفادهٔ این موتور ارائه می‌دهد تا پیاده‌ساز و ایجنت الگوی قطعی داشته باشند.

## پیش‌نیازها

۱. PHP 8.4 با strict types.
۲. کانتینر تزریق وابستگی (یا حل دستی وابستگی‌ها).
۳. پیکربندی طبق جنبهٔ ۰۶.

## سناریو

پیام‌های یک‌بارمصرف. در این سناریو، یک فراخواننده این موتور را ثبت، راه‌اندازی و استفاده می‌کند.

## کد کامل

```php
<?php
declare(strict_types=1);

use Engine\FlashMessagesContract;

// ۱) ساخت و تزریق وابستگی‌ها (از طریق قراردادشان)
/** @var FlashMessagesContract $obj */
$obj = new \Engine\DefaultFlashMessagesImplementation(
    $config['engine.flash-messages'] ?? [],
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
} catch (\Engine\FlashMessagesException $e) {
    // مدیریت خطا طبق جنبهٔ ۱۱
} finally {
    $obj->shutdown();
}
```

## خروجی مورد انتظار

- پس از `boot()`: `isHealthy()` === true.
- در صورت ورودی نامعتبر: استثنا با کد `E_FLASH-MESSAGES_003`.
- پس از `shutdown()`: حالت Shutdown؛ فراخوانی متد قرارداد استثنا می‌دهد.

## سناریوهای جایگزین

۱. خرابی وابستگی: استثنای `E_FLASH-MESSAGES_004`.
۲. swappable: انتخاب پیاده‌سازی جایگزین از پیکربندی.

## چک‌لیست پذیرش

- [ ] مثال end-to-end اجرایی است.
- [ ] چرخهٔ عمر کامل نشان داده شده.
- [ ] مدیریت خطا در مثال هست.
- [ ] خروجی مورد انتظار قطعی است.
