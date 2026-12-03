# 12. تست و اعتبارسنجی — سرویس مدیریت محتوا

> **شناسه:** DOC-SRV-CONTENT-MANAGEMENT-12 · **جزء:** سرویس مدیریت محتوا (Content Management Service) · **جنبه:** تست و اعتبارسنجی
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

ماتریس تست، fixtures، اهداف پوشش و دروازه‌های CI این سرویس را قطعی می‌کند.

## ماتریس تست

| رده | نوع | پوشش |
|---|---|---|
| Unit | منطق Core | ۱۰۰٪ متدهای عمومی |
| Integration | قرارداد + وابستگی | سناریوهای جنبهٔ ۱۳ |
| Error | مسیرهای خطا | همهٔ کدهای جنبهٔ ۱۱ |
| Boundary | حالت‌های مرزی | جدول جنبهٔ ۰۵ |
| Performance | اهداف جنبهٔ ۱۰ | p95 |

## Fixtures

۱. پیکربندی نمونه (جنبهٔ ۰۶).
۲. وابستگی‌های mock از طریق قراردادشان.
۳. دادهٔ نمونه متناسب با مسئولیت.

## اهداف پوشش

- خطوط: ≥ ۹۰٪.
- شاخه‌ها: ≥ ۸۵٪.
- متدهای عمومی قرارداد: ۱۰۰٪.

## نمونهٔ تست

```php
<?php
declare(strict_types=1);

use PHPUnit\Framework\TestCase;
use Service\ContentManagementContract;

final class ContentManagementServiceTest extends TestCase
{
    public function testLifecycleIsHealthyAfterBoot(): void
    {
        $obj = $this->createInstance();
        $obj->register();
        $obj->boot();
        self::assertTrue($obj->isHealthy());
        $obj->shutdown();
    }

    private function createInstance(): ContentManagementContract
    {
        // factory با وابستگی‌های mock
    }
}
```

## دروازه‌های CI

۱. اجرای تست‌ها در هر PR.
۲. پوشش زیر حد مجاز = رد.
۳. تحلیل ایستا (سبک کد بومی) باید پاک باشد.

## چک‌لیست پذیرش

- [ ] ماتریس تست کامل است.
- [ ] fixtures تعریف شده.
- [ ] اهداف پوشش عددی.
- [ ] نمونهٔ تست PHP نوشته شده.
