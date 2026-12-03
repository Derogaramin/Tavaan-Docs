# 13. نمونهٔ عملی — رمز عبور

> **شناسه:** DOC-ENG-PASSWORD-13 · **جزء:** رمز عبور (Password) · **جنبه:** نمونهٔ عملی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

یک مثال کامل end-to-end از استفادهٔ این موتور ارائه می‌دهد تا پیاده‌ساز و ایجنت الگوی قطعی داشته باشند.

## پیش‌نیازها

۱. PHP 8.4 با strict types.
۲. کانتینر تزریق وابستگی (یا حل دستی وابستگی‌ها).
۳. پیکربندی طبق جنبهٔ ۰۶.

## سناریو

هش و اعتبارسنجی رمز عبور. در این سناریو، یک فراخواننده این موتور را ثبت، راه‌اندازی و استفاده می‌کند.

## کد کامل

```php
<?php
declare(strict_types=1);

use Engine\PasswordContract;

// ۱) ساخت و تزریق وابستگی‌ها (از طریق قراردادشان)
/** @var PasswordContract $obj */
$obj = new \Engine\DefaultPasswordImplementation(
    $config['engine.password'] ?? [],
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
} catch (\Engine\PasswordException $e) {
    // مدیریت خطا طبق جنبهٔ ۱۱
} finally {
    $obj->shutdown();
}
```

## خروجی مورد انتظار

- پس از `boot()`: `isHealthy()` === true.
- در صورت ورودی نامعتبر: استثنا با کد `E_PASSWORD_003`.
- پس از `shutdown()`: حالت Shutdown؛ فراخوانی متد قرارداد استثنا می‌دهد.

## سناریوهای جایگزین

۱. خرابی وابستگی: استثنای `E_PASSWORD_004`.
۲. swappable: انتخاب پیاده‌سازی جایگزین از پیکربندی.

## چک‌لیست پذیرش

- [ ] مثال end-to-end اجرایی است.
- [ ] چرخهٔ عمر کامل نشان داده شده.
- [ ] مدیریت خطا در مثال هست.
- [ ] خروجی مورد انتظار قطعی است.
