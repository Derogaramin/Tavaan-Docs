# 11. مدیریت خطا — هستهٔ ORM

> **شناسه:** DOC-ENG-ORM-CORE-11 · **جزء:** هستهٔ ORM (ORM Core) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد هستهٔ ORM

استثناهای اختصاصی: ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping). همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.
