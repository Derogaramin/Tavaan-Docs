# 9. امنیت — سازندهٔ طرح‌واره

> **شناسه:** DOC-ENG-SCHEMA-BUILDER-09 · **جزء:** سازندهٔ طرح‌واره (Schema Builder) · **جنبه:** امنیت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، ملاحظات امنیتی جزء را بررسی می‌کند. ممیزی امنیتی جزء را در مدل تهدید STRIDE و ماتریس تهدید ارزیابی می‌کند و کنترل‌های لازم را فهرست می‌کند. هیچ جزءی بدون ارزیابی امنیتی پذیرفته نمی‌شود.

## در مورد سازندهٔ طرح‌واره

گروه persistence؛ استثناهای اختصاصی: DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException. ارزیابی امنیتی این موتور در ماتریس تهدید-موتور ثبت می‌شود.
