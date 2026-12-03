# 11. مدیریت خطا — ترجمه

> **شناسه:** DOC-ENG-TRANSLATION-11 · **جزء:** ترجمه (Translation) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

## هدف

سلسله‌مراتب استثنا، کدها، بازیابی و fallback این موتور را قطعی می‌کند.

## سلسله‌مراتب استثنا

```php
<?php
namespace Engine;

class TranslationException extends \Engine\EngineException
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
| E_TRANSLATION_001 | NotRegistered | فراخوانی پیش از register |
| E_TRANSLATION_002 | BootFailed | شکست boot |
| E_TRANSLATION_003 | InvalidInput | ورودی نامعتبر |
| E_TRANSLATION_004 | DependencyMissing | وابستگی در دسترس نیست |
| E_TRANSLATION_005 | Shutdown | عملیات پس از shutdown |

## استثناهای اختصاصی

LocalizationException (Locale/Translation/MissingKey).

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
