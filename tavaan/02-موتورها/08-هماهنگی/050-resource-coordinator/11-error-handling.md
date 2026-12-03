# 11. مدیریت خطا — هماهنگ‌کنندهٔ منابع

> **شناسه:** DOC-ENG-RESOURCE-COORDINATOR-11 · **جزء:** هماهنگ‌کنندهٔ منابع (Resource Coordinator) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

سلسله‌مراتب استثنا، کدها، بازیابی و fallback این موتور را قطعی می‌کند.

## سلسله‌مراتب استثنا

```php
<?php
namespace Engine;

class ResourceCoordinatorException extends \Engine\EngineException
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
| E_RESOURCE-COORDINATOR_001 | NotRegistered | فراخوانی پیش از register |
| E_RESOURCE-COORDINATOR_002 | BootFailed | شکست boot |
| E_RESOURCE-COORDINATOR_003 | InvalidInput | ورودی نامعتبر |
| E_RESOURCE-COORDINATOR_004 | DependencyMissing | وابستگی در دسترس نیست |
| E_RESOURCE-COORDINATOR_005 | Shutdown | عملیات پس از shutdown |

## استثناهای اختصاصی

CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime).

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
