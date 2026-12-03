# 11. مدیریت خطا — سازندهٔ طرح‌واره

> **شناسه:** DOC-ENG-SCHEMA-BUILDER-11 · **جزء:** سازندهٔ طرح‌واره (Schema Builder) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

سلسله‌مراتب استثنا، کدها، بازیابی و fallback این موتور را قطعی می‌کند.

## سلسله‌مراتب استثنا

```php
<?php
namespace Engine;

class SchemaBuilderException extends \Engine\EngineException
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
| E_SCHEMA-BUILDER_001 | NotRegistered | فراخوانی پیش از register |
| E_SCHEMA-BUILDER_002 | BootFailed | شکست boot |
| E_SCHEMA-BUILDER_003 | InvalidInput | ورودی نامعتبر |
| E_SCHEMA-BUILDER_004 | DependencyMissing | وابستگی در دسترس نیست |
| E_SCHEMA-BUILDER_005 | Shutdown | عملیات پس از shutdown |

## استثناهای اختصاصی

DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException.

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
