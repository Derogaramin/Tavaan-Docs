# 11. مدیریت خطا — سرویس مدیریت محتوا

> **شناسه:** DOC-SRV-CONTENT-MANAGEMENT-11 · **جزء:** سرویس مدیریت محتوا (Content Management Service) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

سلسله‌مراتب استثنا، کدها، بازیابی و fallback این سرویس را قطعی می‌کند.

## سلسله‌مراتب استثنا

```php
<?php
namespace Service;

class ContentManagementServiceException extends \Service\ServiceException
{
    public function __construct(string $message, int $code = 0, ?\Throwable $previous = null)
    {
        parent::__construct($message, $code, $previous);
    }
}
```

## کدهای خطا

| کد | نام | شرایط |
|---|---|---|
| E_CONTENT-MANAGEMENT_001 | NotRegistered | فراخوانی پیش از register |
| E_CONTENT-MANAGEMENT_002 | BootFailed | شکست boot |
| E_CONTENT-MANAGEMENT_003 | InvalidInput | ورودی نامعتبر |
| E_CONTENT-MANAGEMENT_004 | DependencyMissing | وابستگی در دسترس نیست |
| E_CONTENT-MANAGEMENT_005 | Shutdown | عملیات پس از shutdown |

## استثناهای اختصاصی

`ServiceException` (NotFound/Resolve/Contract/Decorator) و استثناهای دامنهٔ اختصاصی (مثلاً `ContentPublishException`، `CheckoutException`، `MediaVariantException`) که از `DomainException` ارث می‌برند.

## رفتار بازیابی

۱. خطای غیرحیاتی: لاگ + ادامه (در صورت مجاز بودن بقا).
۲. خطای حیاتی: استثنا به بالا + توقف عملیات.
۳. بازیابی خودکار فقط برای خطاهای گذرا (timeout) با retry محدود.

## Fallback

- در صورت swappable و خرابی پیاده‌سازی اصلی، پیاده‌سازی جایگزین باید فعال شود.
- در نبود جایگزین، رفتار طبق حالت بقا (جنبهٔ ۰۵).

## لاگ

- همهٔ استثناها با MessageId و کد عددی لاگ می‌شوند.
- سطح لاگ از پیکربندی (جنبهٔ ۰۶).

## چک‌لیست پذیرش

- [ ] سلسله‌مراتب PHP تعریف شده.
- [ ] کدهای خطا جدول‌بندی شده.
- [ ] بازیابی قطعی است.
- [ ] fallback تعریف شده.
