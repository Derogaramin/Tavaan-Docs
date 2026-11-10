# 9. امنیت — پراکسی تنبل

> **شناسه:** DOC-ENG-LAZY-PROXY-09 · **جزء:** پراکسی تنبل (Lazy Proxy) · **جنبه:** امنیت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، ملاحظات امنیتی جزء را بررسی می‌کند. ممیزی امنیتی جزء را در مدل تهدید STRIDE و ماتریس تهدید ارزیابی می‌کند و کنترل‌های لازم را فهرست می‌کند. هیچ جزءی بدون ارزیابی امنیتی پذیرفته نمی‌شود.

## در مورد پراکسی تنبل

گروه orm؛ استثناهای اختصاصی: ORMException (Hydration/IdentityMap/UnitOfWork/Relationship/LazyProxy/MetadataMapping). ارزیابی امنیتی این موتور در ماتریس تهدید-موتور ثبت می‌شود.
