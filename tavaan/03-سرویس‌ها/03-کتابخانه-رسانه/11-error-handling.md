# 11. مدیریت خطا — سرویس کتابخانهٔ رسانه

> **شناسه:** DOC-SRV-MEDIA-LIBRARY-11 · **جزء:** سرویس کتابخانهٔ رسانه (Media Library Service) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد سرویس کتابخانهٔ رسانه

استثناهای اختصاصی: `ServiceException` (NotFound/Resolve/Contract/Decorator) و استثناهای دامنهٔ اختصاصی (مثلاً `ContentPublishException`، `CheckoutException`، `MediaVariantException`) که از `DomainException` ارث می‌برند. همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.
