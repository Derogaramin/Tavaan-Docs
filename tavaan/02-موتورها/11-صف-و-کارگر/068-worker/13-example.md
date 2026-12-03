# 13. نمونهٔ عملی — کارگر

> **شناسه:** DOC-ENG-WORKER-13 · **جزء:** کارگر (Worker) · **جنبه:** نمونهٔ عملی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

یک مثال کامل end-to-end از استفادهٔ این موتور ارائه می‌دهد تا پیاده‌ساز و ایجنت الگوی قطعی داشته باشند.

## پیش‌نیازها

۱. PHP 8.4 با strict types.
۲. کانتینر تزریق وابستگی (یا حل دستی وابستگی‌ها).
۳. پیکربندی طبق جنبهٔ ۰۶.

## سناریو

مصرف‌کنندهٔ صف با حلقهٔ دائمی (Worker Runtime)؛ تنها موتور لایهٔ ۳ خارج از Coordinatorها. در این سناریو، یک فراخواننده این موتور را ثبت، راه‌اندازی و استفاده می‌کند.

## کد کامل

```php
<?php
declare(strict_types=1);

use Engine\WorkerContract;

// ۱) ساخت و تزریق وابستگی‌ها (از طریق قراردادشان)
/** @var WorkerContract $obj */
$obj = new \Engine\DefaultWorkerImplementation(
    $config['engine.worker'] ?? [],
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
} catch (\Engine\WorkerException $e) {
    // مدیریت خطا طبق جنبهٔ ۱۱
} finally {
    $obj->shutdown();
}
```

## خروجی مورد انتظار

- پس از `boot()`: `isHealthy()` === true.
- در صورت ورودی نامعتبر: استثنا با کد `E_WORKER_003`.
- پس از `shutdown()`: حالت Shutdown؛ فراخوانی متد قرارداد استثنا می‌دهد.

## سناریوهای جایگزین

۱. خرابی وابستگی: استثنای `E_WORKER_004`.
۲. swappable: انتخاب پیاده‌سازی جایگزین از پیکربندی.

## چک‌لیست پذیرش

- [ ] مثال end-to-end اجرایی است.
- [ ] چرخهٔ عمر کامل نشان داده شده.
- [ ] مدیریت خطا در مثال هست.
- [ ] خروجی مورد انتظار قطعی است.
