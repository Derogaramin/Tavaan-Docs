# 11. مدیریت خطا — استخر اتصال

> **شناسه:** DOC-ENG-CONNECTION-POOL-11 · **جزء:** استخر اتصال (Connection Pool) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد استخر اتصال

استثناهای اختصاصی: DatabaseException (Connection/Query/Transaction/Migration/Seeder)؛ MigrationException (Execution/Rollback/Conflict) به‌عنوان فرزند DatabaseException. همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.
