# 11. مدیریت خطا — هماهنگ‌کنندهٔ نقش و سطح

> **شناسه:** DOC-ENG-ROLE-AND-LEVEL-COORDINATOR-11 · **جزء:** هماهنگ‌کنندهٔ نقش و سطح (Role & Level Coordinator) · **جنبه:** مدیریت خطا
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، چگونگی مدیریت خطا در جزء را تعریف می‌کند. ممیزی خطا تضمین می‌کند که همهٔ خطاها استثنای نوع‌دار با کد عددی و MessageId هستند و بازیابی معقول تعریف شده است.

## در مورد هماهنگ‌کنندهٔ نقش و سطح

استثناهای اختصاصی: CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime). همهٔ خطاها باید استثنای نوع‌دار با کد عددی و MessageId باشند و بازیابی معقول تعریف شود.
