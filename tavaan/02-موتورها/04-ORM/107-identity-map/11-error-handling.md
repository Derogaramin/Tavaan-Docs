# 11. مدیریت خطا — نگاشت هویت

> **شناسه:** DOC-ENG-IDENTITY-MAP-11 · **جزء:** نگاشت هویت (Identity Map) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد نگاشت هویت

استثناهای اختصاصی: ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping). همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.
