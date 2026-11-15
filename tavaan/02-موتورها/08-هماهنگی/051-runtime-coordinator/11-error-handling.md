# 11. مدیریت خطا — هماهنگ‌کنندهٔ Runtime

> **شناسه:** DOC-ENG-RUNTIME-COORDINATOR-11 · **جزء:** هماهنگ‌کنندهٔ Runtime (Runtime Coordinator) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد هماهنگ‌کنندهٔ Runtime

استثناهای اختصاصی: CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime). همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.
