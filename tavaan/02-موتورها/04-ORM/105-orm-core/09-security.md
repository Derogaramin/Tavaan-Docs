# 9. امنیت — هستهٔ ORM

> **شناسه:** DOC-ENG-ORM-CORE-09 · **جزء:** هستهٔ ORM (ORM Core) · **جنبه:** امنیت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، ملاحظات امنیتی جزء را بررسی می‌کند. ممیزی امنیتی جزء را در مدل تهدید STRIDE و ماتریس تهدید ارزیابی می‌کند و کنترل‌های لازم را فهرست می‌کند. هیچ جزءی بدون ارزیابی امنیتی پذیرفته نمی‌شود.

## در مورد هستهٔ ORM

گروه orm؛ استثناهای اختصاصی: ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping). ارزیابی امنیتی این موتور در ماتریس تهدید-موتور ثبت می‌شود.
