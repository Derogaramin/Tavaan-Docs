# 9. امنیت — هماهنگ‌کنندهٔ Runtime

> **شناسه:** DOC-ENG-RUNTIME-COORDINATOR-09 · **جزء:** هماهنگ‌کنندهٔ Runtime (Runtime Coordinator) · **جنبه:** امنیت
> **بنیان‌گذار:** Amin Derogar (Derogaramin) · **مقصد رسمی:** [TavaanOfficial](https://github.com/TavaanOfficial)

این جنبه، ملاحظات امنیتی جزء را بررسی می‌کند. ممیزی امنیتی جزء را در مدل تهدید STRIDE و ماتریس تهدید ارزیابی می‌کند و کنترل‌های لازم را فهرست می‌کند. هیچ جزءی بدون ارزیابی امنیتی پذیرفته نمی‌شود.

## در مورد هماهنگ‌کنندهٔ Runtime

گروه orchestration؛ استثناهای اختصاصی: CoordinatorException (Architecture/RoleLevel/Event/Service/Manifest/Resource/Runtime). ارزیابی امنیتی این موتور در ماتریس تهدید-موتور ثبت می‌شود.
