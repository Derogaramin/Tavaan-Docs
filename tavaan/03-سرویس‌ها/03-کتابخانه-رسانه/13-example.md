# 13. نمونهٔ عملی — سرویس کتابخانهٔ رسانه

> **شناسه:** DOC-SRV-MEDIA-LIBRARY-13 · **جزء:** سرویس کتابخانهٔ رسانه (Media Library Service) · **جنبه:** نمونهٔ عملی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

یک مثال کامل end-to-end از استفادهٔ این سرویس ارائه می‌دهد تا پیاده‌ساز و ایجنت الگوی قطعی داشته باشند.

## پیش‌نیازها

۱. PHP 8.4 با strict types.
۲. کانتینر تزریق وابستگی (یا حل دستی وابستگی‌ها).
۳. پیکربندی طبق جنبهٔ ۰۶.

## سناریو

مدیریت متمرکز فایل‌های رسانه‌ای، تولید بندانگشتی، سازماندهی کتابخانهٔ رسانه و اتصال به محتوا. موتورهای موجود Upload/Image/Asset را ارتقا و ترکیب می‌دهد؛ موتور جدیدی نمی‌سازد. در این سناریو، یک فراخواننده این سرویس را ثبت، راه‌اندازی و استفاده می‌کند.

## کد کامل

```php
<?php
declare(strict_types=1);

use Service\MediaLibraryContract;

// ۱) ساخت و تزریق وابستگی‌ها (از طریق قراردادشان)
/** @var MediaLibraryContract $obj */
$obj = new \Service\DefaultMediaLibraryServiceImplementation(
    $config['service.media-library'] ?? [],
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
} catch (\Service\MediaLibraryServiceException $e) {
    // مدیریت خطا طبق جنبهٔ ۱۱
} finally {
    $obj->shutdown();
}
```

## خروجی مورد انتظار

- پس از `boot()`: `isHealthy()` === true.
- در صورت ورودی نامعتبر: استثنا با کد `E_MEDIA-LIBRARY_003`.
- پس از `shutdown()`: حالت Shutdown؛ فراخوانی متد قرارداد استثنا می‌دهد.

## سناریوهای جایگزین

۱. خرابی وابستگی: استثنای `E_MEDIA-LIBRARY_004`.
۲. swappable: انتخاب پیاده‌سازی جایگزین از پیکربندی.

## چک‌لیست پذیرش

- [ ] مثال end-to-end اجرایی است.
- [ ] چرخهٔ عمر کامل نشان داده شده.
- [ ] مدیریت خطا در مثال هست.
- [ ] خروجی مورد انتظار قطعی است.
