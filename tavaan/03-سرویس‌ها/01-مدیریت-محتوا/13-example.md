# 13. نمونهٔ عملی — سرویس مدیریت محتوا

> **شناسه:** DOC-SRV-CONTENT-MANAGEMENT-13 · **جزء:** سرویس مدیریت محتوا (Content Management Service) · **جنبه:** نمونهٔ عملی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

یک مثال کامل end-to-end از استفادهٔ این سرویس ارائه می‌دهد تا پیاده‌ساز و ایجنت الگوی قطعی داشته باشند.

## پیش‌نیازها

۱. PHP 8.4 با strict types.
۲. کانتینر تزریق وابستگی (یا حل دستی وابستگی‌ها).
۳. پیکربندی طبق جنبهٔ ۰۶.

## سناریو

فراهم‌کردن سرویس مشترک برای چرخهٔ حیات محتوا: تعریف انواع پست سفارشی، طبقه‌بندی، برچسب‌گذاری، وضعیت انتشار و اتصال به ویرایشگر محتوا. منطق تکرار مدیریت محتوا را در ماژول‌های Blog،… در این سناریو، یک فراخواننده این سرویس را ثبت، راه‌اندازی و استفاده می‌کند.

## کد کامل

```php
<?php
declare(strict_types=1);

use Service\ContentManagementContract;

// ۱) ساخت و تزریق وابستگی‌ها (از طریق قراردادشان)
/** @var ContentManagementContract $obj */
$obj = new \Service\DefaultContentManagementServiceImplementation(
    $config['service.content-management'] ?? [],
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
} catch (\Service\ContentManagementServiceException $e) {
    // مدیریت خطا طبق جنبهٔ ۱۱
} finally {
    $obj->shutdown();
}
```

## خروجی مورد انتظار

- پس از `boot()`: `isHealthy()` === true.
- در صورت ورودی نامعتبر: استثنا با کد `E_CONTENT-MANAGEMENT_003`.
- پس از `shutdown()`: حالت Shutdown؛ فراخوانی متد قرارداد استثنا می‌دهد.

## سناریوهای جایگزین

۱. خرابی وابستگی: استثنای `E_CONTENT-MANAGEMENT_004`.
۲. swappable: انتخاب پیاده‌سازی جایگزین از پیکربندی.

## چک‌لیست پذیرش

- [ ] مثال end-to-end اجرایی است.
- [ ] چرخهٔ عمر کامل نشان داده شده.
- [ ] مدیریت خطا در مثال هست.
- [ ] خروجی مورد انتظار قطعی است.

<!-- A2-DEEPEN -->

## بسط عمیق: نمونهٔ عملی — سرویس مدیریت محتوا

این بخش یک مثال کامل end-to-end از استفادهٔ این جزء را با دو سناریوی متمایز (مسیر نرمال و مسیر خطا) ارائه می‌دهد. هر سناریو از راه‌اندازی و تزریق وابستگی آغاز می‌شود، چرخهٔ عمر کامل (`register` → `boot` → استفاده → `shutdown`) را طی می‌کند و خروجی مورد انتظار را قطعی می‌کند. هدف آن است که پیاده‌ساز و ایجنت الگوی قطعی و قابل‌کپی برای ادغام این جزء داشته باشند.

### راه‌اندازی و تزریق وابستگی‌ها

پیش از هر چیز، نمونهٔ پیاده‌سازی از طریق قراردادش ساخته می‌شود. وابستگی‌ها از کانتینر تزریق وابستگی (یا حل دستی) به‌صورت قراردادمحور تزریق می‌شوند تا جایگزینی پیاده‌سازی در زمان اجرا ممکن بماند. پیکربندی از کلید مانیفست خوانده می‌شود و در نبود آن، پیش‌فرض خالی به‌کار می‌رود.

```php
<?php
declare(strict_types=1);

use Service\ContentManagementContract;
use Service\ContentManagementServiceException;

// ۱) حل وابستگی‌ها از طریق قراردادشان
$config = $container->get('config');
$options = $config['service.content-management'] ?? [];

// ۲) ساخت نمونهٔ پیاده‌سازی از طریق قرارداد
/** @var ContentManagementContract $obj */
$obj = new \Service\DefaultContentManagementImplementation($options, $container);
```

### سناریو ۱: مسیر نرمال

در این سناریو، چرخهٔ عمر کامل و عملیات اصلی در مسیر موفق طی می‌شود. پس از `boot`، `isHealthy` آمادگی را راستی‌آزمایی می‌کند و عملیات اصلی فراخوانی می‌شود. در پایان `shutdown` منابع را آزاد می‌کند. این مسیر الگوی پایهٔ ادغام است.

```php
<?php
declare(strict_types=1);

use Service\ContentManagementContract;

$obj->register();
$obj->boot();

if ($obj->isHealthy()) {
    $result = $obj->createContent([]);
    echo 'operation completed: ' . get_debug_type($result) . PHP_EOL;
}

$obj->shutdown();
```

#### خروجی مورد انتظار (سناریو ۱)

- پس از `register()` و `boot()`: `isHealthy()` برابر `true`.
- پس از فراخوانی عملیات اصلی: خروجی از نوع اعلام‌شده در قرارداد.
- پس از `shutdown()`: حالت موتور به `Shutdown` و منابع آزاد شده‌اند.
- خط stdout: `operation completed: <نوع خروجی>`.

### سناریو ۲: مسیر خطا

در این سناریو، یک ورودی نامعتبر یا یک خطای عملیاتی شبیه‌سازی می‌شود. عملیات اصلی استثنای اختصاصی پرتاب می‌کند و بلوک `catch` آن را با سطح مناسب مدیریت می‌کند. `finally` همواره `shutdown` را فراخوانی می‌کند تا منابع نشت نکند. این مسیر الگوی مدیریت خطای قطعی است.

```php
<?php
declare(strict_types=1);

use Service\ContentManagementContract;
use Service\ContentManagementServiceException;

$obj->register();
$obj->boot();

try {
    if (! $obj->isHealthy()) {
        // مسیر ناسازگار: آمادگیری موتور برقرار نیست
        throw new ContentManagementServiceException('engine not healthy', 2);
    }
    $result = $obj->createContent([]);
} catch (ContentManagementServiceException $e) {
    error_log('operation failed: ' . $e->getMessage() . ' [code=' . $e->getCode() . ']');
} catch (ContentManagementServiceException $e) {
    error_log('engine error: ' . $e->getMessage());
} finally {
    $obj->shutdown();
}
```

#### خروجی مورد انتظار (سناریو ۲)

- در صورت ورودی نامعتبر: استثنای `ContentManagementServiceException` با کد عددی متناسب پرتاب می‌شود.
- بلوک `catch` پیام و کد را در لاگ خطا ثبت می‌کند.
- `finally` همواره `shutdown()` را فراخوانی می‌کند حتی در مسیر خطا.
- خط stderr: `operation failed: ... [code=...]`.

### سناریوهای جایگزین

۱. **خرابی وابستگی:** اگر وابستگی اعلام‌شده در دسترس نباشد، `boot()` با کد `E_CONTENT-MANAGEMENT_004` شکست می‌خورد؛ وابستگی را نصب/فعال و retry کنید.
۲. **جابه‌جایی پیاده‌سازی (swappable):** اگر `swappable=true` و پیاده‌سازی اصلی شکست خورد، پیاده‌سازی جایگزین از پیکربندی انتخاب و چرخهٔ عمر تازه آغاز می‌شود.
۳. **فراخوانی پس از shutdown:** هر فراخوانی متد قرارداد پس از `shutdown` با کد `E_CONTENT-MANAGEMENT_005` استثنا می‌دهد؛ نمونهٔ جدید بسازید.

### دام‌های رایج و راه‌حل

1. **دام:** ذخیرهٔ محتوا بدون اعتبارسنجی — **راه‌حل:** بارگذاری را پیش از ذخیره اعتبارسنجی کنید
2. **دام:** انتشار بدون بازبینی — **راه‌حل:** محتوا را پیش از انتشار در صف بازبینی بگذارید


### سناریو ۳: جابه‌جایی پیاده‌سازی (swappable)

هنگامی که `swappable=true` و پیاده‌سازی اصلی در `boot` شکست می‌خورد، میزبان پیاده‌سازی جایگزین را از پیکربندی انتخاب و چرخهٔ عمر را تازه آغاز می‌کند. این سناریو الگوی قطعی جابه‌جایی را نشان می‌دهد و نیازمند آن است که هر دو پیاده‌سازی همان قرارداد را پیاده کنند. گزارش جابه‌جایی با سطح `warning` لاگ می‌شود تا قابل‌ردیابی بماند.

```php
<?php
declare(strict_types=1);

use Service\ContentManagementContract;

$implementations = $config['service.content-management']['implementations'] ?? [];
foreach ($implementations as $implClass) {
    /** @var ContentManagementContract $candidate */
    $candidate = new $implClass($options, $container);
    $candidate->register();
    try {
        $candidate->boot();
        if ($candidate->isHealthy()) {
            $obj = $candidate; // پیاده‌سازی پذیرفته‌شده
            break;
        }
    } catch (ContentManagementServiceException $e) {
        error_log('implementation failed: ' . $implClass . ' -> ' . $e->getMessage());
        continue; // تلاش با پیاده‌سازی بعدی
    }
}
if (! isset($obj)) {
    throw new ContentManagementServiceException('no healthy implementation available', 2);
}
// استفاده از $obj با چرخهٔ عمر تازه
```

#### خروجی مورد انتظار (سناریو ۳)

- اگر پیاده‌سازی اول سالم باشد: بدون لاگ warning، `$obj` به آن اشاره می‌کند.
- اگر پیاده‌سازی اول شکست خورد: یک رکورد `warning` با نام کلاس شکست‌خورده، و `$obj` به پیاده‌سازی بعدی اشاره می‌کند.
- اگر هیچ پیاده‌سازی سالم نبود: استثنای `ContentManagementServiceException` با کد عددی پرتاب می‌شود.

### تست پذیرش

این نمونه‌ها باید با تست‌های خودکار پوشش داده شوند. حداقل مجموعهٔ تست پیشنهادی:

۱. تست مسیر نرمال: `isHealthy()` پس از `boot()` برابر `true` و عملیات اصلی خروجی صحیح برمی‌گرداند.
۲. تست مسیر خطا: ورودی نامعتبر استثنای `ContentManagementServiceException` پرتاب و در `catch` قابل‌دریافت است.
۳. تست چرخهٔ عمر: فراخوانی عملیات پیش از `boot()` استثنای حالت پرتاب می‌کند.
۴. تست shutdown: پس از `shutdown()`، `isHealthy()` برابر `false` و فراخوانی عملیات استثنا می‌دهد.
۵. تست swappable (در صورت `swappable=true`): جابه‌جایی به پیاده‌سازی جایگزین هنگام شکست اصلی.

### چک‌لیست پذیرش (بسط‌شده)

- [ ] مثال end-to-end اجرایی و کامل است.
- [ ] چرخهٔ عمر کامل (register→boot→use→shutdown) نشان داده شده.
- [ ] حداقل دو سناریو (نرمال و خطا) با خروجی قطعی ارائه شده.
- [ ] مدیریت خطا با بلوک catch/finally در مثال هست.
- [ ] دام‌های رایج و راه‌حل آن‌ها فهرست شده.
